/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
module

public import ComplexityTheory.Foundations.BinaryString
public import BinaryEncodings.Nat

/-! # Compatibility names for the self-delimiting natural-number code -/

public section
namespace ComplexityTheory.NatPrefixCode

export BinaryEncodings.NatPrefixCode (encode decodePrefix? decode? length_encode
  decodePrefix?_encode_append eq_encode_append_of_decodePrefix?_eq_some decode?_encode
  decode?_encode_append_eq_none
  decodePrefix?_unaryEncodeNat encoding encode_injective)

end ComplexityTheory.NatPrefixCode
