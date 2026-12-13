# proofs

ComplexityTheory formalizes computational complexity theory in Lean 4 on top
of Mathlib.

## Install

Install Lean with `elan`, then clone and build the library:

```bash
git clone https://github.com/windsornguyen/proofs.git
cd proofs
lake exe cache get
lake build --wfail
lake lint
```

To use the package from another Lake project, add this dependency and run
`lake update proofs`. Commit the resulting `lake-manifest.json` to pin the revision.

```toml
[[require]]
name = "proofs"
git = "https://github.com/windsornguyen/proofs.git"
rev = "main"
```

## Use

Import the umbrella module, which exposes every public module in the package:

```lean
import ComplexityTheory
```

See the generated [Lean API reference](https://windsornguyen.github.io/proofs/api/)
for declarations and source links.
