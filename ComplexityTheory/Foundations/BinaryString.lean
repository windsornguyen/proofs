/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
module

public import Proofs.Encoding.BinaryString

/-! # Compatibility names for binary strings and encodings -/

@[expose] public section

namespace ComplexityTheory

export Proofs (BitString FixedBitString bitStringEquivSigma card_fixedBitString)

/-- Retain the namespace used by field notation for `encoding.decisionProblem`. -/
abbrev BinaryEncoding (α : Type*) := Proofs.BinaryEncoding α

namespace BitString
export Proofs.BitString (duplicate unduplicate? unduplicate?_duplicate length_duplicate pair
  pair_nil pair_cons unpair? unpair?_pair length_pair pair_inj pairEncoding)
end BitString

namespace BinaryEncoding
export Proofs.BinaryEncoding (encodeProd decodeProd? prod length_prod_encode)
end BinaryEncoding

end ComplexityTheory
