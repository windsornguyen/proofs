# proofs

I use this repository for mathematical research in Lean 4. The current
library, `ComplexityTheory`, develops computational complexity on top of
Mathlib. Its foundational modules can also be used on their own.

## Use in your project

Match your project's [Lean toolchain](https://github.com/windsornguyen/proofs/blob/main/lean-toolchain)
to the revision you want to use. Add the following dependency to
`lakefile.toml`.

```toml
[[require]]
name = "proofs"
git = "https://github.com/windsornguyen/proofs.git"
rev = "main"
```

Run `lake update proofs` and commit your `lake-manifest.json` to record
the exact revision. This is an active research project, so names and
interfaces may change.

## Try a proof

Suppose you're writing a program that stores formulas as bit strings.
You can use the library's round-trip theorem to show that decoding a
saved formula recovers the original.

Save this example as `Example.lean` in your project.

```lean
import ComplexityTheory.Foundations.FormulaEncoding

open ComplexityTheory

example (φ : BooleanFormula) :
    BooleanFormulaCode.decode? (BooleanFormulaCode.encode φ) = some φ :=
  BooleanFormulaCode.decode?_encode φ
```

Build the imported module and check the example.

```sh
lake build ComplexityTheory.Foundations.FormulaEncoding
lake env lean Example.lean
```

Use `import ComplexityTheory` for the full library. The
[API reference](https://windsornguyen.github.io/proofs/api/) lists the
definitions and theorems, with links to their proofs.

## Reuse and collaboration

You're welcome to use, modify, and redistribute the code under the
[Apache 2.0 license](https://github.com/windsornguyen/proofs/blob/main/LICENSE).
If you find a gap in a definition or a useful generalization, I'd be glad
to hear about it in [Discussions](https://github.com/windsornguyen/proofs/discussions).

To work on the repository itself, follow the
[contribution guide](https://github.com/windsornguyen/proofs/blob/main/CONTRIBUTING.md)
or [run a remote check](remote-checks.md).
