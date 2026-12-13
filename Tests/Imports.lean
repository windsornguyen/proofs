/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
import BinaryEncodings
import ComplexityTheory

/-!
# Downstream imports

The complexity library reuses the binary encodings. A caller can pass
values between the two collections without converting them.
-/

example (x y : BinaryEncodings.BitString) :
    ComplexityTheory.BitString.unpair? (BinaryEncodings.BitString.pair x y) = some (x, y) :=
  ComplexityTheory.BitString.unpair?_pair x y

example (n : Nat) :
    BinaryEncodings.NatPrefixCode.decode? (ComplexityTheory.NatPrefixCode.encode n) = some n :=
  BinaryEncodings.NatPrefixCode.decode?_encode n

example (bits : ComplexityTheory.BitString) (h : bits.length ≤ 8) :
    List.ofFn (ComplexityTheory.BitString.zeroPad 8 bits h) =
      BinaryEncodings.BitString.zeroPadList 8 bits :=
  BinaryEncodings.BitString.ofFn_zeroPad 8 bits h

example (f : ComplexityTheory.BooleanFormula) :
    ComplexityTheory.BooleanFormulaCode.decode? (ComplexityTheory.BooleanFormulaCode.encode f) =
      some f :=
  ComplexityTheory.BooleanFormulaCode.decode?_encode f

example {α : Type} (codec : ComplexityTheory.BinaryEncoding α) (xs : Set α) :
    codec.decisionProblem xs = codec.encode '' xs := rfl

example (cost : ComplexityTheory.CostFunction) (n : Nat) :
    cost.toReal n = (cost n : Real) := rfl
