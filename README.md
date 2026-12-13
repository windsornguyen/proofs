# proofs

I use this repository to explore questions that interest me across mathematics
and theoretical computer science. I organize the Lean code by subject so
you can use a single collection in your own work.

You're welcome to use, adapt, and share the code under the
[Apache 2.0 license](LICENSE).

## Collections

- [`BinaryEncodings`](BinaryEncodings.lean) covers bit strings, pairs,
  self-delimiting natural numbers, and fixed-width padding.
- [`ComplexityTheory`](ComplexityTheory.lean) covers [asymptotic bounds](ComplexityTheory/Foundations/Asymptotics.lean),
  [Boolean formulas](ComplexityTheory/Foundations), [machines](ComplexityTheory/Computability),
  [complexity classes](ComplexityTheory/ComplexityClasses), and
  [proof systems](ComplexityTheory/ProofComplexity).

The Lake package is `proofs`. Import the collection you want by name.

## Reuse a proof

You can import just the definitions and lemmas you need. For example,
`BitString.pair` combines two strings without storing their lengths separately.
The library proves that the decoder always recovers both inputs.

```lean
import BinaryEncodings

open BinaryEncodings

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

To build a single collection and its dependencies, run
`lake build BinaryEncodings` or `lake build ComplexityTheory`.
You can also [run Lake over SSH](docs/remote-checks.md).

[Questions and ideas](https://github.com/windsornguyen/proofs/discussions)
and [contributions](CONTRIBUTING.md) are welcome.
