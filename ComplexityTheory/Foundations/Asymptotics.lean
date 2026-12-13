/-
Copyright (c) 2026 Windsor Nguyen and contributors. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Windsor Nguyen
-/
module

public import Proofs.Asymptotics

/-! # Compatibility names for the shared asymptotic bounds -/

public section
namespace ComplexityTheory

export Proofs (CostFunction)

namespace CostFunction
export Proofs.CostFunction (toReal IsEventuallyBoundedBy isBigO_iff_eventuallyBoundedBy)
end CostFunction

end ComplexityTheory
