# Run Lake over SSH

You can build and lint all collections without installing Lean on your laptop.
Use a trusted x86-64 Linux host with Bash, Python 3.11 or later, Git, curl,
tar, zstd and a C toolchain. Replace `my-builder` with your SSH host.

```sh
scripts/remote-lean my-builder
```

The script sends the worktree's Lean sources, including uncommitted edits and
new files that Git does not ignore, along with the Lake configuration, pins
and worker script. Only send trusted code to a trusted machine.

The worker verifies the pinned Lean download and fetches the required Mathlib
artifacts. Lake builds all collections, runs the linter and checks the import
examples in `Tests/Imports.lean`. The temporary checkout is removed on exit.

## Reuse dependencies

By default the toolchain and dependencies are temporary too. To keep them
between runs, choose an absolute path to a private directory on the worker.

```sh
PROOFS_REMOTE_CACHE=/home/me/.cache/proofs scripts/remote-lean my-builder
```

Allow several GiB per set of pins. Runs sharing a cache entry take turns
because Lake can write to dependency build directories. Each run builds
the research modules in a fresh checkout.
