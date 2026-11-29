import Proved

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace FrozenManuscript

def ProjectorBlocksClaim : Prop := ∀ (R : Type) [Ring R] (p x : R),
  x = p*x*p + p*x*(1-p) + (1-p)*x*p + (1-p)*x*(1-p)

theorem projectorBlocks : ProjectorBlocksClaim := by
  intro R _ p x
  noncomm_ring

def DoubleCommutatorClaim : Prop := ∀ (R : Type) [Ring R] (p x : R),
  p*p=p → p*(p*x-x*p)-(p*x-x*p)*p = p*x*(1-p)+(1-p)*x*p

theorem doubleCommutator : DoubleCommutatorClaim := by
  intro R _ p x hp
  calc
    p*(p*x-x*p)-(p*x-x*p)*p = (p*p)*x+x*(p*p)-2*(p*x*p) := by noncomm_ring
    _ = p*x*(1-p)+(1-p)*x*p := by rw [hp]; noncomm_ring

def NoDownstreamRecoveryClaim : Prop := ∀ (X Y Z : Type) (E : X → Y)
    (f : Y → Z) (x y : X), E x = E y → f (E x) = f (E y)

theorem noDownstreamRecovery : NoDownstreamRecoveryClaim := by
  intro X Y Z E f x y h
  exact congrArg f h

def constrainedChannel (p : Fin 3 → ℚ) : Fin 2 → ℚ := ![p 0+p 1,p 2]
def constrainedReverse (p : Fin 2 → ℚ) : Fin 3 → ℚ := ![p 0/3,2*p 0/3,p 1]
def ConditionalChannelClaim : Prop := ∀ a : ℚ,
  constrainedReverse (constrainedChannel ![a/3,2*a/3,1-a]) = ![a/3,2*a/3,1-a] ∧
  constrainedChannel ![-1,1,0] = ![0,0]

theorem conditionalChannel : ConditionalChannelClaim := by
  intro a
  constructor <;> ext i <;> fin_cases i <;>
    norm_num [constrainedChannel,constrainedReverse] <;> ring

def B5 : Matrix (Fin 2) (Fin 2) ℚ := !![25,30;30,36]
def B6 : Matrix (Fin 2) (Fin 2) ℚ := !![36,30;30,25]
def Swap2 : Matrix (Fin 2) (Fin 2) ℚ := !![0,1;1,0]
def RankFaceClaim : Prop :=
  Swap2*B5*Swap2=B6 ∧ Swap2*Swap2=1 ∧ B5.det=0 ∧ B6.det=0 ∧
  Matrix.trace B5=61 ∧ Matrix.trace B6=61 ∧
  (11:ℤ)^2+60^2=61^2 ∧
  (2640:ℚ)/2641 + 1/2641 = 1

theorem rankFaces : RankFaceClaim := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;>
      norm_num [B5,B6,Swap2,Matrix.mul_apply,Fin.sum_univ_succ]
  · ext i j; fin_cases i <;> fin_cases j <;>
      norm_num [Swap2,Matrix.mul_apply,Fin.sum_univ_succ]
  all_goals norm_num [B5,B6,Matrix.det_fin_two,Matrix.trace,Fin.sum_univ_succ]

def SharedFactorClaim : Prop := ∀ (a b c : ℚ), b ≠ 0 → c ≠ 0 → (c*a)/(c*b)=a/b

theorem sharedFactor : SharedFactorClaim := by
  intro a b c hb hc
  field_simp

def ShearClaim : Prop := ∀ (X Y : Type) [AddCommGroup Y] (P : X → Y),
  Function.LeftInverse (fun p : X×Y => (p.1,p.2-P p.1)) (fun p : X×Y => (p.1,P p.1+p.2)) ∧
  Function.RightInverse (fun p : X×Y => (p.1,p.2-P p.1)) (fun p : X×Y => (p.1,P p.1+p.2))

theorem shear : ShearClaim := by
  intro X Y _ P
  constructor <;> intro p <;> ext <;> simp <;> abel

def MovingExtractionClaim : Prop :=
  ∀ (X Y : Type) [AddCommGroup X] [AddCommGroup Y]
    (P0 P1 : X →+ Y) (s0 s1 : X) (F0 F1 : Y),
    (P1 s1+F1)-(P0 s0+F0) =
      (F1-F0)+P0 (s1-s0)+(P1 s1-P0 s1)

theorem movingExtraction : MovingExtractionClaim := by
  intro X Y _ _ P0 P1 s0 s1 F0 F1
  simp only [map_sub]
  abel

def LinearHistoryClaim : Prop :=
  (3*(2:ℤ)-1=5) ∧ (3*(2:ℤ)-0=6) ∧
  (3*(5:ℤ)-2=13) ∧ (3*(13:ℤ)-5=34) ∧ (3*(34:ℤ)-13=89)

theorem linearHistory : LinearHistoryClaim := by
  unfold LinearHistoryClaim
  decide

def GaloisMonotonicityClaim : Prop := ∀ (X C : Type) (R : X → C → Prop)
    (cs ds : Set C), cs ⊆ ds → persistenceF R ds ⊆ persistenceF R cs

theorem galoisMonotonicity : GaloisMonotonicityClaim := by
  intro X C R cs ds h x hx c hc
  exact hx c (h hc)

def ActionExpansionClaim : Prop :=
  ∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V)
    (oldActions newActions : Set Act), oldActions ⊆ newActions →
    Submodule.span K {r | ∃ q ∈ Q, ∃ w : List Act,
      (∀ a ∈ w, a ∈ oldActions) ∧ pullWord A w q = r} ≤
    Submodule.span K {r | ∃ q ∈ Q, ∃ w : List Act,
      (∀ a ∈ w, a ∈ newActions) ∧ pullWord A w q = r}

theorem actionExpansion : ActionExpansionClaim := by
  intro K V Act _ _ _ Q A oldActions newActions h
  apply Submodule.span_mono
  rintro r ⟨q,hq,w,hw,hr⟩
  exact ⟨q,hq,w,fun a ha => h (hw a ha),hr⟩

def ZeroQuotientInsufficiencyClaim : Prop :=
  ∀ (X : Type) (q : X → ℚ),
    (∃ x y, q x ≠ q y) → ¬ Recoverable (fun _ : X => ()) q

theorem zeroQuotientInsufficiency : ZeroQuotientInsufficiencyClaim := by
  intro X q ⟨x,y,hxy⟩ h
  exact hxy ((fibreCriterion X Unit ℚ (fun _ => ()) q).mp h x y rfl)

end FrozenManuscript
