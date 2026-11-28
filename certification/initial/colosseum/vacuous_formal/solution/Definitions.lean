set_option autoImplicit false
universe u
structure Source (K : Type u) where
  first : K
  second : K
  third : K
  hidden : K
abbrev Frame (_K : Type u) := Unit
def recover {K : Type u} (_x : Source K) : Frame K := ()
def sourceStep {K : Type u} [Add K] [Mul K] [OfNat K 2]
    (x : Source K) : Source K :=
  ⟨2 * x.first + x.second, x.first + x.third, x.third, 2 * x.hidden⟩
def frameStep {K : Type u} (x : Frame K) : Frame K := x
def iterate {X : Type u} (f : X → X) : Nat → X → X
  | 0, x => x
  | n + 1, x => iterate f n (f x)
def CognitionClaim : Prop :=
  ∀ (K : Type) [Add K] [Mul K] [OfNat K 2] (n : Nat) (x : Source K),
    recover (iterate sourceStep n x) = iterate (@frameStep K) n (recover x)
def NonuniqueSourceClaim : Prop :=
  ∃ (x y : Source Nat), x ≠ y ∧ recover x = recover y
