import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Fin

set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace TorusCounting
open Finset

def parity {n L : ℕ} (x : Fin n → ZMod L) : Prop := Even (∑ i, (x i).val)

def translate {n L : ℕ} (i : Fin n) (a : ZMod L) :
    (Fin n → ZMod L) ≃ (Fin n → ZMod L) where
  toFun x := Function.update x i (x i + a)
  invFun x := Function.update x i (x i - a)
  left_inv x := by
    funext j
    by_cases h : j = i
    · subst j; simp
    · simp [h]
  right_inv x := by
    funext j
    by_cases h : j = i
    · subst j; simp
    · simp [h]

theorem even_step {L : ℕ} [NeZero L] (hL : 4 ≤ L) (hE : Even L)
    (a : ZMod L) (t : ℕ) :
    Even (a.val + t) ↔ ¬ Even ((a + 1).val + t) := by
  haveI : Fact (1 < L) := ⟨by omega⟩
  have ha := ZMod.val_lt a
  rw [ZMod.val_add, ZMod.val_one]
  rw [Nat.even_iff] at hE
  by_cases h : a.val + 1 < L
  · rw [Nat.mod_eq_of_lt h]
    simp only [Nat.even_iff]
    omega
  · have heq : a.val + 1 = L := by omega
    rw [heq, Nat.mod_self]
    simp only [Nat.even_iff]
    omega

theorem sum_update_val {n L : ℕ} (x : Fin n → ZMod L) (i : Fin n) (a : ZMod L) :
    (∑ j, (Function.update x i a j).val) =
      a.val + ∑ j ∈ univ.erase i, (x j).val := by
  have hfun : (fun j => (Function.update x i a j).val) =
      Function.update (fun j => (x j).val) i a.val := by
    funext j
    by_cases h : j = i <;> simp [h]
  rw [hfun, sum_update_of_mem (mem_univ i)]
  have he : (univ : Finset (Fin n)) \ {i} = univ.erase i := by ext j; simp
  rw [he]

theorem parity_translate {n L : ℕ} [NeZero L] (hL : 4 ≤ L) (hE : Even L)
    (i : Fin n) (x : Fin n → ZMod L) :
    parity x ↔ ¬ parity (translate i 1 x) := by
  unfold parity
  change Even (∑ j, (x j).val) ↔
    ¬ Even (∑ j, (Function.update x i (x i + 1) j).val)
  rw [sum_update_val]
  have hs := sum_erase_add univ (fun j => (x j).val) (mem_univ i)
  rw [← hs, Nat.add_comm (∑ j ∈ univ.erase i, (x j).val)]
  exact even_step hL hE (x i) _

theorem parity_card (n L : ℕ) (hn : 0 < n) (hL : 4 ≤ L) (hE : Even L) :
    Nat.card {x : Fin n → ZMod L // parity x} = L^n / 2 := by
  classical
  haveI : NeZero L := ⟨by omega⟩
  let i : Fin n := ⟨0, hn⟩
  let e : {x : Fin n → ZMod L // parity x} ≃ {x : Fin n → ZMod L // ¬ parity x} :=
    Equiv.subtypeEquiv (translate i 1) (fun x => parity_translate hL hE i x)
  have he := Fintype.card_congr e
  have ht := Fintype.card_congr (Equiv.sumCompl (fun x : Fin n → ZMod L => parity x))
  rw [Fintype.card_sum, ← he] at ht
  have hc : Fintype.card (Fin n → ZMod L) = L^n := by simp [Fintype.card_pi_const]
  rw [hc] at ht
  rw [Nat.card_eq_fintype_card]
  omega

noncomputable def headEquiv {n L k : ℕ} (hk : k ≤ L) [NeZero L] :
    {x : Fin (n+1) → ZMod L // (x 0).val < k} ≃
      Fin k × (Fin n → ZMod L) where
  toFun x := (⟨(x.1 0).val, x.2⟩, Fin.tail x.1)
  invFun y := ⟨Fin.cons (y.1.val : ZMod L) y.2, by
    simpa only [Fin.cons_zero, ZMod.val_natCast, Nat.mod_eq_of_lt (lt_of_lt_of_le y.1.isLt hk)] using y.1.isLt⟩
  left_inv x := by
    apply Subtype.ext
    simpa only [ZMod.natCast_zmod_val] using Fin.cons_self_tail x.1
  right_inv y := by
    rcases y with ⟨a, tail⟩
    simp only [Fin.cons_zero, Fin.tail_cons]
    congr 1
    apply Fin.ext
    simpa only [ZMod.val_natCast] using Nat.mod_eq_of_lt (lt_of_lt_of_le a.isLt hk)

theorem slab_card (n L : ℕ) (hn : 0 < n) (hL : 4 ≤ L) (hE : Even L) :
    Nat.card {x : Fin n → ZMod L // (x ⟨0, hn⟩).val < L/2} = L^n/2 := by
  haveI : NeZero L := ⟨by omega⟩
  cases n with
  | zero => omega
  | succ m =>
    have h := Nat.card_congr (headEquiv (n:=m) (L:=L) (k:=L/2) (by omega))
    rw [Nat.card_prod, Nat.card_pi] at h
    simp only [Nat.card_fin, Nat.card_zmod, prod_const, card_univ, Fintype.card_fin] at h
    change Nat.card {x : Fin (m+1) → ZMod L // (x 0).val < L/2} = _
    rw [h]
    have hdiv : 2 * (L/2) = L := Nat.mul_div_cancel' (even_iff_two_dvd.mp hE)
    have heq : (L/2 * L^m) * 2 = L^(m+1) := by
      calc
        (L/2 * L^m) * 2 = L^m * (2 * (L/2)) := by ring
        _ = L^m * L := by rw [hdiv]
        _ = L^(m+1) := (pow_succ L m).symm
    omega


def adjacent (n L : ℕ) (x y : Fin n → ZMod L) : Prop :=
  ∃ i, (y i = x i + 1 ∨ y i = x i - 1) ∧ ∀ j, j ≠ i → y j = x j

noncomputable def cut (n L : ℕ) (S : Set (Fin n → ZMod L)) : ℕ :=
  Nat.card {p : (Fin n → ZMod L) × (Fin n → ZMod L) |
    adjacent n L p.1 p.2 ∧ p.1 ∈ S ∧ p.2 ∉ S}

def direction {L : ℕ} (d : Bool) : ZMod L := if d then 1 else -1

def step {n L : ℕ} (x : Fin n → ZMod L) (i : Fin n) (d : Bool) :=
  Function.update x i (x i + direction d)

theorem one_ne_zero {L : ℕ} [NeZero L] (hL : 4 ≤ L) : (1 : ZMod L) ≠ 0 := by
  intro h
  have hval := congrArg ZMod.val h
  haveI : Fact (1 < L) := ⟨by omega⟩
  simp [ZMod.val_one] at hval

theorem two_ne_zero {L : ℕ} [NeZero L] (hL : 4 ≤ L) : (2 : ZMod L) ≠ 0 := by
  intro h
  have hd : L ∣ 2 := (ZMod.natCast_eq_zero_iff 2 L).mp (by simpa using h)
  have := Nat.le_of_dvd (by decide : 0 < 2) hd
  omega

theorem direction_ne_zero {L : ℕ} [NeZero L] (hL : 4 ≤ L) (d : Bool) :
    (direction d : ZMod L) ≠ 0 := by
  cases d <;> simp [direction, one_ne_zero hL]

theorem step_changed {n L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (x : Fin n → ZMod L) (i : Fin n) (d : Bool) : step x i d i ≠ x i := by
  simpa [step] using direction_ne_zero hL d

theorem step_injective {n L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (x : Fin n → ZMod L) : Function.Injective (fun z : Fin n × Bool => step x z.1 z.2) := by
  rintro ⟨i, d⟩ ⟨j, e⟩ h
  have hij : i = j := by
    by_contra hn
    have hv := congrFun h i
    have hj : step x j e i = x i := by simp [step, hn]
    exact step_changed hL x i d (hv.trans hj)
  subst j
  have hv := congrFun h i
  have hd : (direction d : ZMod L) = direction e := by simpa [step] using hv
  have hde : d = e := by
    cases d <;> cases e
    · rfl
    · exfalso
      change (-1 : ZMod L) = 1 at hd
      have h2 : (2 : ZMod L) = 0 := by
        calc
          (2 : ZMod L) = 1 + 1 := by ring
          _ = -1 + 1 := congrArg (fun z : ZMod L => z + 1) hd.symm
          _ = 0 := by ring
      exact two_ne_zero hL h2
    · exfalso
      change (1 : ZMod L) = -1 at hd
      have h2 : (2 : ZMod L) = 0 := by
        calc
          (2 : ZMod L) = 1 + 1 := by ring
          _ = -1 + 1 := congrArg (fun z : ZMod L => z + 1) hd
          _ = 0 := by ring
      exact two_ne_zero hL h2
    · rfl
  subst e
  rfl

theorem adjacent_iff_step {n L : ℕ} (x y : Fin n → ZMod L) :
    adjacent n L x y ↔ ∃ i d, step x i d = y := by
  constructor
  · rintro ⟨i, hi, hj⟩
    rcases hi with hi | hi
    · refine ⟨i, true, ?_⟩
      funext j
      by_cases h : j = i
      · subst j; simpa [step, direction] using hi.symm
      · simp [step, h, hj j h]
    · refine ⟨i, false, ?_⟩
      funext j
      by_cases h : j = i
      · subst j; simpa [step, direction, sub_eq_add_neg] using hi.symm
      · simp [step, h, hj j h]
  · rintro ⟨i, d, rfl⟩
    refine ⟨i, ?_, ?_⟩
    · cases d <;> simp [step, direction, sub_eq_add_neg]
    · intro j h
      simp [step, h]


theorem step_parity {n L : ℕ} [NeZero L] (hL : 4 ≤ L) (hE : Even L)
    (x : Fin n → ZMod L) (i : Fin n) (d : Bool) :
    parity (step x i d) ↔ ¬ parity x := by
  classical
  cases d
  · have h := parity_translate hL hE i (step x i false)
    have hc : translate i 1 (step x i false) = x := by
      funext j
      by_cases hj : j = i
      · subst j; simp [translate, step, direction]
      · simp [translate, step, hj]
    rwa [hc] at h
  · have h := not_congr (parity_translate hL hE i x)
    simpa [translate, step, direction] using h.symm

noncomputable def bipartiteCutEquiv {n L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (S : Set (Fin n → ZMod L))
    (cross : ∀ x ∈ S, ∀ i d, step x i d ∉ S) :
    ({x // x ∈ S} × (Fin n × Bool)) ≃
      {p : (Fin n → ZMod L) × (Fin n → ZMod L) |
        adjacent n L p.1 p.2 ∧ p.1 ∈ S ∧ p.2 ∉ S} := by
  classical
  let f : ({x // x ∈ S} × (Fin n × Bool)) →
      {p : (Fin n → ZMod L) × (Fin n → ZMod L) |
        adjacent n L p.1 p.2 ∧ p.1 ∈ S ∧ p.2 ∉ S} := fun z =>
    ⟨(z.1.1, step z.1.1 z.2.1 z.2.2),
      (adjacent_iff_step _ _).mpr ⟨_, _, rfl⟩, z.1.2, cross _ z.1.2 _ _⟩
  apply Equiv.ofBijective f
  constructor
  · rintro ⟨x, i, d⟩ ⟨y, j, e⟩ h
    have hxy : x = y := Subtype.ext (congrArg (fun z => z.1.1) h)
    subst y
    have hstep : step x.1 i d = step x.1 j e := congrArg (fun z => z.1.2) h
    have hinj := step_injective hL x.1
    have hij := @hinj (i, d) (j, e) hstep
    exact congrArg (fun z => (x, z)) hij
  · intro z
    obtain ⟨i, d, hi⟩ := (adjacent_iff_step _ _).mp z.2.1
    refine ⟨(⟨z.1.1, z.2.2.1⟩, i, d), ?_⟩
    apply Subtype.ext
    exact Prod.ext rfl hi

theorem parity_cut_card (n L : ℕ) (hn : 0 < n) (hL : 4 ≤ L) (hE : Even L) :
    cut n L {x | parity x} = n * L^n := by
  haveI : NeZero L := ⟨by omega⟩
  have hc := Nat.card_congr (bipartiteCutEquiv (n:=n) hL {x | parity x}
    (fun x hx i d hp => ((step_parity hL hE x i d).mp hp) hx))
  have hb : Nat.card Bool = 2 := by simp [Nat.card_eq_fintype_card]
  rw [Nat.card_prod, Nat.card_prod, Nat.card_fin, hb] at hc
  change Nat.card {x : Fin n → ZMod L // parity x} * (n*2) = cut n L {x | parity x} at hc
  rw [parity_card n L hn hL hE] at hc
  rw [← hc]
  have hdiv : 2 * (L^n / 2) = L^n := by
    have hpow : 2 ∣ L^n := dvd_pow (even_iff_two_dvd.mp hE) (by omega)
    exact Nat.mul_div_cancel' hpow
  calc
    L^n / 2 * (n * 2) = n * (2 * (L^n / 2)) := by ring
    _ = n * L^n := by rw [hdiv]


theorem slab_plus {L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (a : ZMod L) (ha : a.val < L/2) :
    ¬ (a+1).val < L/2 ↔ a.val + 1 = L/2 := by
  haveI : Fact (1 < L) := ⟨by omega⟩
  rw [ZMod.val_add, ZMod.val_one, Nat.mod_eq_of_lt (by omega)]
  omega

theorem slab_minus {L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (a : ZMod L) (ha : a.val < L/2) :
    ¬ (a-1).val < L/2 ↔ a.val = 0 := by
  haveI : Fact (1 < L) := ⟨by omega⟩
  by_cases hz : a.val = 0
  · have haz : a = 0 := ZMod.val_injective L (by simpa using hz)
    haveI : NeZero (1 : ZMod L) := ⟨one_ne_zero hL⟩
    rw [haz, zero_sub, ZMod.val_neg_of_ne_zero, ZMod.val_one]
    simp only [ZMod.val_zero]
    exact iff_true_intro (not_lt_of_ge (Nat.le_sub_one_of_lt (Nat.div_lt_self (by omega : 0 < L) (by decide : 1 < 2))))
  · rw [ZMod.val_sub (by rw [ZMod.val_one]; omega), ZMod.val_one]
    omega

def boundaryX {n L : ℕ} (d : Bool) (tail : Fin n → ZMod L) : Fin (n+1) → ZMod L :=
  Fin.cons (if d then (L/2-1 : ℕ) else 0) tail

def boundaryY {n L : ℕ} (d : Bool) (tail : Fin n → ZMod L) : Fin (n+1) → ZMod L :=
  step (boundaryX d tail) 0 d

theorem boundary_cross {n L : ℕ} [NeZero L] (hL : 4 ≤ L)
    (d : Bool) (tail : Fin n → ZMod L) :
    (boundaryX d tail 0).val < L/2 ∧ ¬ (boundaryY d tail 0).val < L/2 := by
  have hk : 0 < L/2 := by omega
  cases d
  · simp only [boundaryX, boundaryY, step, direction, Bool.false_eq_true, ↓reduceIte,
      Fin.cons_zero, Function.update_self, Nat.cast_zero, ← sub_eq_add_neg]
    constructor
    · simpa using hk
    · exact (slab_minus hL 0 (by simpa using hk)).mpr (by simp)
  · have ha : ((L/2-1 : ℕ) : ZMod L).val = L/2-1 := by
      rw [ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
    simp only [boundaryX, boundaryY, step, direction, ↓reduceIte,
      Fin.cons_zero, Function.update_self]
    constructor
    · rw [ha]; omega
    · apply (slab_plus hL _ (by rw [ha]; omega)).mpr
      rw [ha]; omega

noncomputable def slabCutEquiv (n L : ℕ) [NeZero L] (hL : 4 ≤ L) :
    (Bool × (Fin n → ZMod L)) ≃
      {p : (Fin (n+1) → ZMod L) × (Fin (n+1) → ZMod L) |
        adjacent (n+1) L p.1 p.2 ∧ (p.1 0).val < L/2 ∧ ¬ (p.2 0).val < L/2} := by
  classical
  let f : (Bool × (Fin n → ZMod L)) →
      {p : (Fin (n+1) → ZMod L) × (Fin (n+1) → ZMod L) |
        adjacent (n+1) L p.1 p.2 ∧ (p.1 0).val < L/2 ∧ ¬ (p.2 0).val < L/2} := fun z =>
    ⟨(boundaryX z.1 z.2, boundaryY z.1 z.2),
      (adjacent_iff_step _ _).mpr ⟨0, z.1, rfl⟩, boundary_cross hL z.1 z.2⟩
  apply Equiv.ofBijective f
  constructor
  · rintro ⟨d, a⟩ ⟨e, b⟩ h
    have hx : boundaryX d a = boundaryX e b := congrArg (fun z => z.1.1) h
    have ht : a = b := by
      have := congrArg Fin.tail hx
      simpa [boundaryX] using this
    subst b
    have hy : step (boundaryX d a) 0 d = step (boundaryX e a) 0 e :=
      congrArg (fun z => z.1.2) h
    rw [← hx] at hy
    have hinj := step_injective hL (boundaryX d a)
    have hd := congrArg Prod.snd (@hinj (0, d) (0, e) hy)
    change d = e at hd
    subst e
    rfl
  · intro z
    obtain ⟨i, d, hi⟩ := (adjacent_iff_step _ _).mp z.2.1
    have hi0 : i = 0 := by
      by_contra hn
      have hcoord : z.1.2 0 = z.1.1 0 := by
        rw [← hi]
        simp [step, Ne.symm hn]
      exact z.2.2.2 (by rw [hcoord]; exact z.2.2.1)
    subst i
    have hx : boundaryX d (Fin.tail z.1.1) = z.1.1 := by
      have hval : (boundaryX d (Fin.tail z.1.1) 0).val = (z.1.1 0).val := by
        have hy := z.2.2.2
        rw [← hi] at hy
        cases d
        · have hz : (z.1.1 0).val = 0 := (slab_minus hL _ z.2.2.1).mp (by simpa [step, direction, sub_eq_add_neg] using hy)
          simpa [boundaryX] using hz.symm
        · have hz : (z.1.1 0).val + 1 = L/2 := (slab_plus hL _ z.2.2.1).mp (by simpa [step, direction] using hy)
          simp only [boundaryX, ↓reduceIte, Fin.cons_zero, ZMod.val_natCast]
          rw [Nat.mod_eq_of_lt (by omega)]
          omega
      have hz : boundaryX d (Fin.tail z.1.1) 0 = z.1.1 0 := ZMod.val_injective L hval
      change Fin.cons _ (Fin.tail z.1.1) = z.1.1
      simpa only [boundaryX, Fin.cons_zero] using
        (congrArg (fun a => Fin.cons a (Fin.tail z.1.1)) hz).trans (Fin.cons_self_tail z.1.1)
    refine ⟨(d, Fin.tail z.1.1), ?_⟩
    apply Subtype.ext
    apply Prod.ext hx
    change step (boundaryX d (Fin.tail z.1.1)) 0 d = _
    rw [hx]
    exact hi

theorem slab_cut_card (n L : ℕ) (hn : 0 < n) (hL : 4 ≤ L) :
    cut n L {x | (x ⟨0, hn⟩).val < L/2} = 2 * L^(n-1) := by
  haveI : NeZero L := ⟨by omega⟩
  cases n with
  | zero => omega
  | succ m =>
    have h := Nat.card_congr (slabCutEquiv m L hL)
    rw [Nat.card_prod, Nat.card_pi] at h
    simp only [Nat.card_eq_fintype_card, Fintype.card_bool, ZMod.card, prod_const, card_univ,
      Fintype.card_fin] at h
    change cut (m+1) L {x | (x 0).val < L/2} = 2 * L^m
    exact h.symm

#print axioms parity_card
#print axioms parity_cut_card
#print axioms slab_card
#print axioms slab_cut_card
end TorusCounting
