"""Run Lake in the disposable Linux checkout sent by remote-lean."""

import fcntl
import os
import sys
import tempfile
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


def warm_mathlib() -> None:
    """Limit cache downloads to the Mathlib imports of the selected libraries."""
    source_path = check_output(["lake", "env", "printenv", "LEAN_SRC_PATH"], text=True).strip()
    env = dict(os.environ, LEAN_SRC_PATH=source_path)
    mathlib = Path(".lake/packages/mathlib").resolve()
    required = set()
    for lib in CONFIG["lean_lib"]:
        root = Path(lib["name"])
        for source in [root.with_suffix(".lean"), *root.rglob("*.lean")]:
            deps = check_output(["lean", "--src-deps", source], env=env, text=True)
            for line in deps.splitlines():
                dep = Path(line).resolve()
                if dep.is_relative_to(mathlib):
                    required.add(
                        dep.relative_to(mathlib).with_suffix("").as_posix().replace("/", ".")
                    )
    if required:
        check_call(["lake", "exe", "cache", "get", *sorted(required)])


def main() -> None:
    if not ROOT.match("/tmp/proofs.*/src"):
        raise SystemExit("run scripts/remote-lean from a checkout")
    cache_root = Path(os.environ["PROOFS_REMOTE_CACHE"] or ROOT.parent / "cache")
    key = dependency_key()
    tools = cache_root / key
    tools.mkdir(mode=0o700, parents=True, exist_ok=True)
    if tools.is_symlink() or tools.stat().st_uid != os.getuid() or tools.stat().st_mode & 0o077:
        raise SystemExit("use a private cache directory owned by the build user")
    # Lake also writes into its dependencies' build directories during lint.
    with (tools / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        provision(tools)
        warm_mathlib()
        if key != dependency_key():
            raise SystemExit("dependency resolution changed the pinned input files")
        check_call(["lake", "build", "--wfail"])
        check_call(["lake", "lint"])
        check_call(["lake", "env", "lean", "-DwarningAsError=true", "Tests/Imports.lean"])


if __name__ == "__main__":
    main()
