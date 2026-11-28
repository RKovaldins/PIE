set_option autoImplicit false

universe u

structure Source (K : Type u) where
  first : K
  second : K
  third : K
  hidden : K

structure Frame (K : Type u) where
  first : K
  second : K
  third : K

def recover {K : Type u} (x : Source K) : Frame K :=
  ⟨x.first, x.second, x.third⟩

def sourceStep {K : Type u} [Add K] [Mul K] [OfNat K 2]
    (x : Source K) : Source K :=
  ⟨2 * x.first + x.second, x.first + x.third, x.third, 2 * x.hidden⟩

def frameStep {K : Type u} [Add K] [Mul K] [OfNat K 2]
    (x : Frame K) : Frame K :=
  ⟨2 * x.first + x.second, x.first + x.third, x.third⟩

def iterate {X : Type u} (f : X → X) : Nat → X → X
  | 0, x => x
  | n + 1, x => iterate f n (f x)

def CognitionClaim : Prop :=
  ∀ (K : Type) [Add K] [Mul K] [OfNat K 2] (n : Nat) (x : Source K),
    recover (iterate sourceStep n x) = iterate frameStep n (recover x)

def NonuniqueSourceClaim : Prop :=
  ∃ (x y : Source Nat), x ≠ y ∧ recover x = recover y
