/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
module

public import BinaryEncodings.BinaryString

/-!
# Fixed-width binary strings

Convert lists of known length to indexed bit strings. Extend shorter lists
to a specified width using false bits, with an explicit proof of fit.
-/

@[expose] public section

namespace BinaryEncodings

namespace BitString

/-- Convert a list of known length into the corresponding fixed-length string. -/
def toFixed {width : Nat} (bits : BitString) (hLength : bits.length = width) :
    FixedBitString width := fun index => bits.get (Fin.cast hLength.symm index)

/-- Converting a list to fixed length and back preserves every bit. -/
@[simp] theorem ofFn_toFixed {width : Nat} (bits : BitString)
    (hLength : bits.length = width) :
    List.ofFn (toFixed bits hLength) = bits := by
  apply List.ext_get
  · simp [hLength]
  · intro index hLeft hRight
    simp [toFixed]

/-- Append false bits until `bits` reaches `width`; callers prove it already fits. -/
def zeroPadList (width : Nat) (bits : BitString) : BitString :=
  bits ++ List.replicate (width - bits.length) false

/-- Zero padding reaches the requested width exactly when the payload fits. -/
theorem length_zeroPadList {width : Nat} {bits : BitString}
    (hFits : bits.length ≤ width) :
    (zeroPadList width bits).length = width := by
  simp [zeroPadList]
  omega

/-- Embed a fitting variable-length string into an exact-width binary string. -/
def zeroPad (width : Nat) (bits : BitString) (hFits : bits.length ≤ width) :
    FixedBitString width :=
  toFixed (zeroPadList width bits) (length_zeroPadList hFits)

/-- Reading an exact-width zero-padded string recovers its explicit list form. -/
@[simp] theorem ofFn_zeroPad (width : Nat) (bits : BitString)
    (hFits : bits.length ≤ width) :
    List.ofFn (zeroPad width bits hFits) = zeroPadList width bits := by
  simp [zeroPad]

end BitString

end BinaryEncodings
