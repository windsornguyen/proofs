"""Linux-only bsmr experiment for the proofs checkout sent by remote-lean."""

import fcntl
import json
import os
import shlex
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from hashlib import sha256
from pathlib import Path
from subprocess import check_call, check_output

import tomllib

ROOT = Path.cwd()
CONFIG = tomllib.loads(Path("lakefile.toml").read_text())
INPUTS = ["lean-toolchain", "lakefile.toml", "lake-manifest.json"]
# SHA-256 of the published x86-64 Linux release archive.
LEAN = "4.36.0"
DIGEST = "2b7ab1ed8b92d2e6abfaf41344823b510064dbc9c0260cac73eb496ab2dea6eb"


def provision(tools: Path) -> None:
    if (
        sys.platform != "linux"
        or os.uname().machine != "x86_64"
        or Path("lean-toolchain").read_text().strip() != f"leanprover/lean4:v{LEAN}"
    ):
        raise SystemExit("expected x86-64 Linux and the pinned Lean release")
    prefix = tools / f"lean-{LEAN}-linux"
    if not prefix.exists():
        archive = ROOT.parent / "lean.tar.zst"
        url = f"https://github.com/leanprover/lean4/releases/download/v{LEAN}/{prefix.name}.tar.zst"
        check_call(["curl", "-fsSL", "--retry", "3", url, "-o", archive])
        if check_output(["sha256sum", archive], text=True).split()[0] != DIGEST:
            raise SystemExit("Lean archive digest mismatch")
        # Extract next to the destination, then publish the finished tree.
        with tempfile.TemporaryDirectory(dir=tools) as tmp:
            check_call(["tar", "--zstd", "-xf", archive, "-C", tmp])
            (Path(tmp) / prefix.name).rename(prefix)
    os.environ["PATH"] = f"{prefix}/bin:" + os.environ["PATH"]
    # Bound leantar's parallel decompression on many-core workers.
    os.environ["RAYON_NUM_THREADS"] = "8"
    os.environ["LEAN_NUM_THREADS"] = "8"
    os.environ["XDG_CACHE_HOME"] = str(tools / "cache")
    os.environ["MATHLIB_CACHE_DIR"] = str(tools / "mathlib-cache")
    packages = tools / "packages"
    packages.mkdir(exist_ok=True)
    Path(".lake").mkdir()
    Path(".lake/packages").symlink_to(packages)


def dependency_key() -> str:
    inputs = [sha256(Path(file).read_bytes()).digest() for file in INPUTS]
    return sha256(bytes.fromhex(DIGEST) + b"".join(inputs)).hexdigest()


def worker() -> None:
    cache_root = Path(os.environ["PROOFS_REMOTE_CACHE"] or ROOT.parent / "cache")
    key = dependency_key()
    tools = cache_root / key
    tools.mkdir(mode=0o700, parents=True, exist_ok=True)
    if tools.is_symlink() or tools.stat().st_uid != os.getuid() or tools.stat().st_mode & 0o077:
        raise SystemExit("use a private cache directory owned by the build user")
    with (tools / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        provision(tools)
        check_call(["lake", "env", "python3", __file__, "--plan"])
        if key != dependency_key():
            raise SystemExit("dependency resolution changed the pinned input files")

    # Never share a daemon or mutable checkout with another job.
    os.environ["HOME"] = str(ROOT.parent)
    os.environ["XDG_CACHE_HOME"] = str(ROOT.parent / "xdg")
    os.environ["BSMR_LOCAL_CACHE_DIR"] = str(tools / "actions")
    check_call(["bsmr", "init"])
    try:
        check_call(["bsmr", "build", "--local-only", "-j", "6", "//:ComplexityTheory"])
    finally:
        check_call(["bsmr", "kill"])


def options(table: dict, prefix: str = "") -> dict:
    result = {}
    for key, value in table.items():
        name = prefix + key
        if isinstance(value, dict):
            result.update(options(value, name + "."))
        else:
            result[name] = value
    return result


def plan() -> None:
    lean = Path(check_output(["lean", "--print-prefix"], text=True).strip()) / "bin/lean"
    # Exclude Lake's project outputs. Local imports must come from bsmr actions.
    external = os.pathsep.join(
        str(Path(path).resolve())
        for path in os.environ["LEAN_PATH"].split(os.pathsep)
        if path and Path(path).resolve() != ROOT / ".lake/build/lib/lean"
    )
    sources = {
        path.resolve(): path.with_suffix("").as_posix().replace("/", ".")
        for lib in CONFIG["lean_lib"]
        for path in [Path(lib["name"] + ".lean"), *sorted(Path(lib["name"]).rglob("*.lean"))]
    }

    def imports(source: Path) -> list[Path]:
        deps = check_output([lean, "--src-deps", source], text=True).splitlines()
        return [Path(dep).resolve() for dep in deps]

    # Parse the real module headers, including public and multiline imports.
    with ThreadPoolExecutor(max_workers=4) as pool:
        direct = dict(zip(sources.values(), pool.map(imports, sources)))
    mathlib = Path(".lake/packages/mathlib").resolve()
    required = {
        p.relative_to(mathlib).with_suffix("").as_posix().replace("/", ".")
        for deps in direct.values()
        for p in deps
        if p.is_relative_to(mathlib)
    }
    if required:
        check_call(["lake", "exe", "cache", "get", *sorted(required)])

    @cache
    def closure(name: str) -> set[str]:
        deps = {sources[p] for p in direct[name] if p in sources}
        return deps.union(*(closure(dep) for dep in deps))

    compiler = shlex.join([str(lean), "-j2", "-DwarningAsError=true"])
    # The package identity is part of the compiled module. Match Lake's setup
    # for this package, resolving imports from our staged files via LEAN_PATH.
    setup = {
        "package": CONFIG["name"],
        "options": options(CONFIG["leanOptions"]),
        "isModule": True,
        "importArts": {},
        "plugins": [],
        "dynlibs": [],
    }
    with Path("BUILD.bsmr").open("x") as build:
        for path, name in sources.items():
            source = path.relative_to(ROOT)
            if not all(part.isidentifier() for part in name.split(".")):
                raise ValueError(f"unsupported module name {name!r}")
            header = Path(f"{name}.setup.json")
            header.write_text(json.dumps(dict(setup, name=name)))
            # Lean resolves each namespace under one root and follows source symlinks.
            # Stage just the transitive imports and a regular copy of this source.
            steps = [
                f'mkdir -p "$OUT/{source.parent}"',
                f'cp -L --parents {source} "$TMPDIR/"',
                *(f'cp -R $(location :{dep})/. "$TMPDIR/"' for dep in sorted(closure(name))),
                f'export LEAN_PATH="$TMPDIR":{shlex.quote(external)}',
                f'{compiler} --setup={header} -R "$TMPDIR" -o "$OUT/{source.with_suffix(".olean")}" "$TMPDIR/{source}"',
            ]
            inputs = [str(source), str(header), *INPUTS]
            print(
                f"genrule(name={name!r}, srcs={inputs!r}, out='lib', cmd={json.dumps(' && '.join(steps))})",
                file=build,
            )


if __name__ == "__main__":
    if not ROOT.match("/tmp/proofs.*/src"):
        raise SystemExit("run scripts/remote-lean from a checkout")
    {"--worker": worker, "--plan": plan}[sys.argv[1]]()
