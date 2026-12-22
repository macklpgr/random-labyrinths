/- Parity step in the cylinder argument. The input consists of the
   crossing counts of all finite components meeting the cut, together
   with the number of cut edges not accounted for by these components. -/
import Std
namespace OddCut
theorem oddPower (n d : Nat) : (2*n+1)^d % 2 = 1 := by
  induction d with
  | zero => simp
  | succ d ih => rw [Nat.pow_succ, Nat.mul_mod, ih]; simp
theorem paired (xs : List Nat) (h : ∀ x ∈ xs, x % 2 = 0) :
    xs.sum % 2 = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.sum_cons, Nat.add_mod, h x (by simp), ih (by
      intro y hy
      exact h y (by simp [hy]))]
theorem escape (n d outside : Nat) (xs : List Nat)
    (h : ∀ x ∈ xs, x % 2 = 0)
    (partition : xs.sum + outside = (2*n+1)^d) :
    outside % 2 = 1 ∧ 0 < outside := by
  have u := oddPower n d
  rw [← partition, Nat.add_mod, paired xs h] at u
  omega
end OddCut
#print axioms OddCut.oddPower
#print axioms OddCut.paired
#print axioms OddCut.escape
