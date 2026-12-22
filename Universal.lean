import Std
namespace Fused

def across (h : Nat → Nat → Bool) : Nat → Bool
  | 0 => false
  | i+1 => (across h i) ^^ h i 0

def potential (h v : Nat → Nat → Bool) (i : Nat) : Nat → Bool
  | 0 => across h i
  | j+1 => (potential h v i j) ^^ v i j

theorem vertical (h v : Nat → Nat → Bool) (i j : Nat) :
    (potential h v i j ^^ potential h v i (j+1)) = v i j := by
  simp only [potential]
  cases potential h v i j <;> cases v i j <;> decide

private theorem moveUp (a b c d e f : Bool) (base : (a ^^ b) = c)
    (face : (c ^^ d) = (e ^^ f)) : ((a ^^ e) ^^ (b ^^ d)) = f := by
  revert base face
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;> decide

theorem horizontal (h v : Nat → Nat → Bool) (m n : Nat)
    (closed : ∀ i j, i < m → j < n →
      (h i j ^^ v (i+1) j) = (v i j ^^ h i (j+1)))
    (i j : Nat) (hi : i < m) (hj : j ≤ n) :
    (potential h v i j ^^ potential h v (i+1) j) = h i j := by
  induction j with
  | zero =>
    simp only [potential, across]
    cases across h i <;> cases h i 0 <;> decide
  | succ j ih =>
    simp only [potential]
    exact moveUp _ _ _ _ _ _ (ih (by omega)) (closed i j hi (by omega))

structure Diamond (V F : Type) where
  u : V
  v : V
  f : F
  g : F

variable {V F : Type}
def EvenFace (c : V → F → Bool) (d : Diamond V F) : Prop :=
  (c d.u d.f ^^ c d.v d.f) = (c d.u d.g ^^ c d.v d.g)

def Mono (c : V → F → Bool) (d : Diamond V F) : Prop :=
  c d.u d.f = c d.v d.f ∧ c d.u d.f = c d.u d.g ∧ c d.u d.f = c d.v d.g

theorem pairingParity (a b c d : Bool) :
    ((a = b ∧ c = d) ∨ (a = c ∧ b = d) ∨ (a = d ∧ b = c)) ↔
    (a ^^ b) = (c ^^ d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

variable (inc : V → F → Prop) (patch J : Diamond V F → Prop)

def ExactPatch : Prop :=
  ∀ c : V → F → Bool, (∀ d, patch d → EvenFace c d) →
    ∃ (p : V → Bool) (s : F → Bool), ∀ x y, inc x y → c x y = (p x ^^ s y)

def Forced (x : V) (y : F) (x' : V) (y' : F) : Prop :=
  ∀ c : V → F → Bool, (∀ d, patch d → EvenFace c d) →
    (∀ d, J d → Mono c d) → c x y = c x' y'

private theorem cancelL (a b c : Bool) (h : (a ^^ b) = (a ^^ c)) : b = c := by
  revert h
  cases a <;> cases b <;> cases c <;> decide

private theorem cancelR (a b c : Bool) (h : (a ^^ c) = (b ^^ c)) : a = b := by
  revert h
  cases a <;> cases b <;> cases c <;> decide

-- Connectivity is characterized by equality under every constant-on-edges bit.
theorem universal (exactness : ExactPatch inc patch)
    (corners : ∀ d, J d → inc d.u d.f ∧ inc d.v d.f ∧ inc d.u d.g)
    (x x' : V) (y y' : F) (h : inc x y) (h' : inc x' y') :
    Forced patch J x y x' y' ↔
    (∀ p : V → Bool, (∀ d, J d → p d.u = p d.v) → p x = p x') ∧
    (∀ s : F → Bool, (∀ d, J d → s d.f = s d.g) → s y = s y') := by
  constructor
  · intro force
    constructor
    · intro p hp
      apply force (fun a _ => p a)
      · intro d _
        rfl
      · intro d hd
        exact ⟨hp d hd, rfl, hp d hd⟩
    · intro s hs
      apply force (fun _ b => s b)
      · intro d _
        simp [EvenFace]
      · intro d hd
        exact ⟨rfl, hs d hd, hs d hd⟩
  · rintro ⟨primal, dual⟩ c parity junction
    obtain ⟨p,s,rep⟩ := exactness c parity
    have hp : ∀ d, J d → p d.u = p d.v := by
      intro d hd
      obtain ⟨h1,h2,_⟩ := corners d hd
      apply cancelR _ _ (s d.f)
      rw [← rep _ _ h1, ← rep _ _ h2]
      exact (junction d hd).1
    have hs : ∀ d, J d → s d.f = s d.g := by
      intro d hd
      obtain ⟨h1,_,h3⟩ := corners d hd
      apply cancelL (p d.u)
      rw [← rep _ _ h1, ← rep _ _ h3]
      exact (junction d hd).2.1
    rw [rep _ _ h, rep _ _ h', primal p hp, dual s hs]

#print axioms vertical
#print axioms horizontal
#print axioms pairingParity
#print axioms universal
end Fused
