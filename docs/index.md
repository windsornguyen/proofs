# proofs

I keep my mathematical research here. The [`Proofs` library](https://windsornguyen.github.io/proofs/api/Proofs.html)
contains reusable definitions and theorems. [`ComplexityTheory`](https://windsornguyen.github.io/proofs/api/ComplexityTheory.html)
applies them to computational complexity.

## Use in your project

Match your project's [Lean toolchain](https://github.com/windsornguyen/proofs/blob/main/lean-toolchain)
to the revision you want to use. Add this dependency to `lakefile.toml`.

```toml
[[require]]
name = "proofs"
git = "https://github.com/windsornguyen/proofs.git"
rev = "main"
```

Run `lake update proofs` and commit your `lake-manifest.json` to record
the exact revision. Names and interfaces may change as the research develops.

## Choose an import

Use `import Proofs` for all the shared foundations, or choose a narrower
module. For example, the pair encoding doubles each bit of its first input
and inserts a two-bit delimiter. This gives an exact size bound.

```lean
import Proofs.Encoding.BinaryString

open Proofs

example (x y : BitString) : (BitString.pair x y).length = 2 * x.length + 2 + y.length :=
  BitString.length_pair x y
```

Save the example as `Example.lean` and check it with Lake.

```sh
lake build Proofs.Encoding.BinaryString
lake env lean Example.lean
```

For the full complexity library, use `import ComplexityTheory`. You can
also import a single module such as the Boolean formula codec.

```lean
import ComplexityTheory.Foundations.FormulaEncoding

open ComplexityTheory

example (φ : BooleanFormula) :
    BooleanFormulaCode.decode? (BooleanFormulaCode.encode φ) = some φ :=
  BooleanFormulaCode.decode?_encode φ
```

The original `ComplexityTheory.Foundations` import paths for binary strings,
natural numbers and asymptotic bounds remain available. New code that only
needs those results can import `Proofs.Encoding` or `Proofs.Asymptotics` directly.

## Reuse and collaboration

You're welcome to use, modify, and redistribute the code under the
[Apache 2.0 license](https://github.com/windsornguyen/proofs/blob/main/LICENSE).
If you find a gap in a definition or a useful generalization, I'd be glad
to hear about it in [Discussions](https://github.com/windsornguyen/proofs/discussions).

To work on the repository itself, follow the
[contribution guide](https://github.com/windsornguyen/proofs/blob/main/CONTRIBUTING.md)
or [run a remote check](remote-checks.md).
