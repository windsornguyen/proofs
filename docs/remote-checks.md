# Remote checks with bsmr

If you want to check the Lean sources without compiling on your laptop, you
can run the repository's experimental [bsmr](https://github.com/dedalus-labs/bsmr)
build on a trusted SSH host. Lake remains the reference build for the library,
lint checks, and documentation.

## Check a working tree

Use an x86-64 Linux host with Bash, Python 3.11 or later, Git, curl, tar,
zstd, a C toolchain, and bsmr. The runner was tested with bsmr 0.0.22.
Replace `my-builder` with your SSH host and run this from the repository root.

```sh
scripts/remote-lean my-builder
```

The script sends Lean sources, including uncommitted edits and new modules
that Git does not ignore, along with the Lake configuration, dependency
pins, and build planner. Only send code you trust to a host you trust.

The worker downloads the pinned Lean archive, verifies its SHA-256 digest,
and fetches the imported Mathlib modules from the upstream cache. Lean
reports the source dependencies. The planner generates one bsmr action per
module, executed on the SSH host. These actions use tools outside the
action sandbox and assume this package's current imports and options.

## Reuse earlier builds

By default the checkout, daemon, and caches are temporary. To reuse work
between runs, choose an absolute path to a private cache on the worker.

```sh
PROOFS_REMOTE_CACHE=/home/me/.cache/proofs scripts/remote-lean my-builder
```

The checkout and daemon are still temporary. The directory retains the
toolchain, dependencies, and bsmr action results. Allow several GiB for
each set of pins.
