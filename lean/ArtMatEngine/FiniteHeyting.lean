/-
A dependency-free Lean encoding of the finite Heyting algebras A_n used by
the Art-Mat-Engine research implementation. A subset of Fin n is represented
by its characteristic function; `none` is a fresh greatest element strictly
above the full subset `e`.
-/
namespace ArtMatEngine

/-- Carrier: powerset of `Fin n`, together with a fresh greatest element. -/
abbrev A (n : Nat) := Option (Fin n → Bool)

/-- Characteristic function of the empty subset. -/
def emptyBits {n : Nat} : Fin n → Bool := fun _ => false

/-- Characteristic function of the full subset, denoted `e` in the paper. -/
def fullBits {n : Nat} : Fin n → Bool := fun _ => true

/-- The bottom element of A_n. -/
def bottom {n : Nat} : A n := some emptyBits

/-- The full powerset element e; it is not the greatest element. -/
def e {n : Nat} : A n := some fullBits

/-- A fresh greatest element, distinct from every powerset element. -/
def top {n : Nat} : A n := none

/-- Count the true coordinates in the characteristic function. -/
def atomCount : (n : Nat) → (Fin n → Bool) → Nat
  | 0, _ => 0
  | Nat.succ n, bits => (if bits 0 then 1 else 0) + atomCount n (fun i => bits i.succ)


/-- The empty subset has no atoms. -/
@[simp] theorem atomCount_emptyBits (n : Nat) : atomCount n emptyBits = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [atomCount, emptyBits, if_false, Nat.zero_add]
      simpa [emptyBits] using ih

/-- The full subset contains every atom. -/
@[simp] theorem atomCount_fullBits (n : Nat) : atomCount n fullBits = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [atomCount, fullBits, if_true]
      have hfull : atomCount n (fun _ => true) = n := by
        simpa [fullBits] using ih
      rw [hfull]
      simp [Nat.add_comm]

/-- Decide finite subset inclusion by a pointwise finite predicate. -/
def subsetTest {n : Nat} (x y : Fin n → Bool) : Bool :=
  decide (∀ i, x i = true → y i = true)

/-- The Boolean subset decision is exactly pointwise inclusion. -/
theorem subsetTest_eq_true_iff {n : Nat} (x y : Fin n → Bool) :
    subsetTest x y = true ↔ ∀ i, x i = true → y i = true := by
  simp [subsetTest]

/-- The lattice order on A_n. -/
def le {n : Nat} (x y : A n) : Prop :=
  match x, y with
  | none, none => True
  | none, some _ => False
  | some _, none => True
  | some xs, some ys => ∀ i, xs i = true → ys i = true

/-- Meet: intersection on subsets and identity against the fresh top. -/
def meet {n : Nat} : A n → A n → A n
  | none, y => y
  | x, none => x
  | some xs, some ys => some (fun i => xs i && ys i)

/-- Join: union on subsets and the fresh top as an absorbing greatest value. -/
def join {n : Nat} : A n → A n → A n
  | none, _ => none
  | _, none => none
  | some xs, some ys => some (fun i => xs i || ys i)

/-- Heyting implication for the powerset part with a fresh greatest element. -/
def implication {n : Nat} : A n → A n → A n
  | none, y => y
  | _, none => none
  | some xs, some ys =>
      if subsetTest xs ys then none
      else some (fun i => !(xs i) || ys i)

/-- Heyting negation. -/
def negate {n : Nat} (x : A n) : A n := implication x bottom

/-- Every element lies below the fresh greatest element. -/
@[simp] theorem le_top {n : Nat} (x : A n) : le x top := by
  cases x <;> simp [le, top]

/-- The bottom element lies below every element. -/
@[simp] theorem bottom_le {n : Nat} (x : A n) : le bottom x := by
  cases x with
  | none => simp [le, bottom]
  | some bits => simp [le, bottom, emptyBits]

/-- The full subset e is a powerset element, never the fresh top. -/
theorem e_ne_top (n : Nat) : (e : A n) ≠ top := by
  intro h
  cases h

/-- The fresh top is not below e; hence e is strictly below top. -/
theorem not_top_le_e (n : Nat) : ¬ le (top : A n) e := by
  simp [le, top, e]

/-- The full subset is below the fresh top. -/
@[simp] theorem e_le_top (n : Nat) : le (e : A n) top := le_top e

end ArtMatEngine
