# proofs

This is where I work through mathematical questions in Lean. My current focus
is computational complexity, particularly how the length of a proof relates
to the work it takes to check it.

You're welcome to use, adapt, and share the Lean code in your own projects
under the [Apache 2.0 license](LICENSE).

## Using the library

The Lake package is called `proofs`. Its first library is
[`ComplexityTheory`](ComplexityTheory.lean), built on [Mathlib](https://github.com/leanprover-community/mathlib4).
You can import just the part you need.

For example, if two Boolean formulas have the same binary encoding, the
library lets you conclude that the formulas are identical.

```lean
import ComplexityTheory.Foundations.FormulaEncoding

open ComplexityTheory

example {φ ψ : BooleanFormula}
    (h : BooleanFormulaCode.encode φ = BooleanFormulaCode.encode ψ) : φ = ψ :=
  BooleanFormulaCode.encode_injective h
```

[Add the library to a Lean project](docs/index.md#use-in-your-project) ·
[Browse the API](https://windsornguyen.github.io/proofs/api/)

## Where to start

- [Foundations](ComplexityTheory/Foundations) covers bit strings, formula
  encodings, restrictions, and asymptotic bounds.
- [Computability](ComplexityTheory/Computability) develops machine constructions
  and polynomial-time computation certificates.
- [Complexity classes](ComplexityTheory/ComplexityClasses) defines what it means
  for a decider to run in polynomial time.
- [Proof complexity](ComplexityTheory/ProofComplexity) covers proof systems,
  verifiers, proof lengths, and simulations between systems.

## Working in this repository

With [Lean and Elan](https://lean-lang.org/install/) installed, run these
commands from the repository root.

```sh
lake exe cache get
lake build --wfail
lake lint
```

See [remote checks](docs/remote-checks.md) to work without a local Lean build.
[Questions and ideas](https://github.com/windsornguyen/proofs/discussions)
and [contributions](CONTRIBUTING.md) are welcome.
