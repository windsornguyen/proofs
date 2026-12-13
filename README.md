# proofs

This is where I work through mathematical questions in Lean. My current focus
is computational complexity, particularly how the length of a proof relates
to the work it takes to check it.

You're welcome to use, adapt, and share the code in your own projects under
the [Apache 2.0 license](LICENSE).

## Libraries

The Lake package `proofs` contains two libraries built on
[Mathlib](https://github.com/leanprover-community/mathlib4).

- [`Proofs`](Proofs.lean) provides reusable [binary encodings](Proofs/Encoding.lean)
  and [asymptotic bounds](Proofs/Asymptotics.lean). It builds independently.
- [`ComplexityTheory`](ComplexityTheory.lean) uses those foundations to study
  [Boolean formulas](ComplexityTheory/Foundations), [machines](ComplexityTheory/Computability),
  [complexity classes](ComplexityTheory/ComplexityClasses), and
  [proof systems](ComplexityTheory/ProofComplexity).

## Reuse a proof

You can import just the definitions and lemmas you need. For example,
`BitString.pair` combines two strings without storing their lengths separately.
The library proves that the decoder always recovers both inputs.

```lean
import Proofs.Encoding

open Proofs

example (x y : BitString) : BitString.unpair? (BitString.pair x y) = some (x, y) :=
  BitString.unpair?_pair x y
```

[Add the package to your project](docs/index.md#use-in-your-project) ·
[Browse the API](https://windsornguyen.github.io/proofs/api/)

## Build

With [Lean and Elan](https://lean-lang.org/install/) installed, run these
commands from the repository root.

```sh
lake exe cache get
lake build --wfail
lake lint
```

Use `lake build Proofs` to build just the shared library. You can also
[run Lake over SSH](docs/remote-checks.md).

[Questions and ideas](https://github.com/windsornguyen/proofs/discussions)
and [contributions](CONTRIBUTING.md) are welcome.
