import Lean

namespace ExtrapolationLattices

/-- The quotient bounds leave four ordered norm pairs, with the indicated
trace and norm of the multiplication endomorphism. -/
theorem trace_norm_cases (v w tr : Int) (hv : 1 ≤ v ∧ v ≤ 2)
    (hw : 1 ≤ w ∧ w ≤ 2) (htr : tr = 1 + v - w) :
    (tr = 1 ∧ v = 1) ∨ (tr = 0 ∧ v = 1) ∨
    (tr = 2 ∧ v = 2) ∨ (tr = 1 ∧ v = 2) := by omega

/-- The respective quadratic discriminants are the three stated values. -/
theorem discriminants (v w tr d : Int) (hv : 1 ≤ v ∧ v ≤ 2)
    (hw : 1 ≤ w ∧ w ≤ 2) (htr : tr = 1 + v - w)
    (hd : d = tr * tr - 4 * v) :
    d = -3 ∨ d = -4 ∨ d = -7 := by
  rcases trace_norm_cases v w tr hv hw htr with h | h | h | h <;>
    rcases h with ⟨rfl, rfl⟩ <;> omega

#print axioms trace_norm_cases
#print axioms discriminants
end ExtrapolationLattices
