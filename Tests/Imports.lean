/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
import Proofs
import ComplexityTheory

/-!
# Downstream imports

Both namespaces must refer to the same encodings. No conversion should
be required at the boundary between libraries.
-/

example (x y : Proofs.BitString) :
    ComplexityTheory.BitString.unpair? (Proofs.BitString.pair x y) = some (x, y) :=
  ComplexityTheory.BitString.unpair?_pair x y

example (n : Nat) :
    Proofs.NatPrefixCode.decode? (ComplexityTheory.NatPrefixCode.encode n) = some n :=
  Proofs.NatPrefixCode.decode?_encode n

example (bits : ComplexityTheory.BitString) (h : bits.length ≤ 8) :
    List.ofFn (ComplexityTheory.BitString.zeroPad 8 bits h) =
      Proofs.BitString.zeroPadList 8 bits :=
  Proofs.BitString.ofFn_zeroPad 8 bits h

example (f : ComplexityTheory.BooleanFormula) :
    ComplexityTheory.BooleanFormulaCode.decode? (ComplexityTheory.BooleanFormulaCode.encode f) =
      some f :=
  ComplexityTheory.BooleanFormulaCode.decode?_encode f

example {α : Type} (codec : ComplexityTheory.BinaryEncoding α) (xs : Set α) :
    codec.decisionProblem xs = codec.encode '' xs := rfl

example (f g : Proofs.CostFunction) :
    ComplexityTheory.CostFunction.IsEventuallyBoundedBy f g ↔
      Proofs.CostFunction.IsEventuallyBoundedBy f g := Iff.rfl
