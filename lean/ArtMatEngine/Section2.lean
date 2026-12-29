import ArtMatEngine.D3Laws

namespace ArtMatEngine

/-!
Section 2 of Carai–Kurtzhals–Moraschini, “An Addendum to The Theory of
Implicit Operations” (arXiv:2601.00006v2).

The finite algebra and quotient are represented by explicit inductive
carriers. This keeps all finite case analysis inside Lean core, without
Mathlib, classical choice, or executable finite-search axioms.
-/

/-- The eight elements of the expanded Heyting chain C8. -/
inductive S2C8 where
  | zero | a1 | a2 | a3 | a4 | a5 | a6 | one
  deriving DecidableEq, Repr

open S2C8

def s2Rank : S2C8 → Nat
  | zero => 0 | a1 => 1 | a2 => 2 | a3 => 3
  | a4 => 4 | a5 => 5 | a6 => 6 | one => 7

def s2Meet (x y : S2C8) : S2C8 := if s2Rank x ≤ s2Rank y then x else y
def s2Join (x y : S2C8) : S2C8 := if s2Rank x ≤ s2Rank y then y else x
def s2Implication (x y : S2C8) : S2C8 :=
  if s2Rank x ≤ s2Rank y then one else y

/-- The non-lattice operation tables in the Section 2 expansion. -/
def s2Plus (x y : S2C8) : S2C8 :=
  if x = zero then
    if y = a6 then a6 else if y = one then a6
    else if y = a3 then a5 else a2
  else if y = a1 then a1 else a2

def s2Multiply (x y : S2C8) : S2C8 :=
  if x = a4 ∧ y = a6 then one else zero

def s2Box (x : S2C8) : S2C8 := if x = a5 then one else zero

def s2Diamond (x : S2C8) : S2C8 :=
  match x with
  | zero | a6 | one => one
  | a1 | a2 => a1
  | a3 | a5 => a3
  | a4 => a5

/-- The unary operation implicitly defined by exists z (x + y = Diamond z). -/
def s2Implicit (x : S2C8) : S2C8 := if x = zero then a3 else a1

def s2PP (x y : S2C8) : Prop := ∃ z, s2Plus x y = s2Diamond z

/-- Exact graph theorem for the Section 2 existential-positive formula. -/
theorem s2_pp_iff_graph (x y : S2C8) : s2PP x y ↔ y = s2Implicit x := by
  constructor
  · rintro ⟨z, h⟩
    cases x <;> cases y <;> cases z <;>
      simp [s2PP, s2Plus, s2Diamond, s2Implicit] at h ⊢
  · intro h
    subst y
    cases x with
    | zero => exact ⟨a4, by decide⟩
    | a1 => exact ⟨a1, by decide⟩
    | a2 => exact ⟨a1, by decide⟩
    | a3 => exact ⟨a1, by decide⟩
    | a4 => exact ⟨a1, by decide⟩
    | a5 => exact ⟨a1, by decide⟩
    | a6 => exact ⟨a1, by decide⟩
    | one => exact ⟨a1, by decide⟩

theorem s2_pp_total_unique :
    ∀ x : S2C8, ∃ y : S2C8, s2PP x y ∧ ∀ z, s2PP x z → z = y := by
  intro x
  refine ⟨s2Implicit x, (s2_pp_iff_graph x _).2 rfl, ?_⟩
  intro z hz
  exact (s2_pp_iff_graph x z).1 hz

theorem s2_pp_value_zero : s2PP zero a3 := by
  exact (s2_pp_iff_graph zero a3).2 rfl

theorem s2_pp_value_nonzero (x : S2C8) (hx : x ≠ zero) :
    s2PP x a1 := by
  have h : s2Implicit x = a1 := by simp [s2Implicit, hx]
  exact (s2_pp_iff_graph x a1).2 h.symm

/-- C = A minus a4, the proper subalgebra in Claim 2.2. -/
def s2InC (x : S2C8) : Prop := x ≠ a4

def s2CClosed : Prop :=
  s2InC zero ∧ s2InC one ∧ s2InC a5 ∧
  (∀ x, s2InC x → s2InC (s2Box x) ∧ s2InC (s2Diamond x) ∧ s2InC (s2Implicit x)) ∧
  (∀ x y, s2InC x → s2InC y →
    s2InC (s2Meet x y) ∧ s2InC (s2Join x y) ∧
    s2InC (s2Implication x y) ∧ s2InC (s2Plus x y) ∧
    s2InC (s2Multiply x y))

theorem s2_C_is_closed : s2CClosed := by
  unfold s2CClosed s2InC
  refine ⟨by decide, by decide, by decide, ?_, ?_⟩
  · intro x hx
    cases x <;> simp [s2Box, s2Diamond, s2Implicit, hx]
  · intro x y hx hy
    cases x <;> cases y <;>
      simp_all [s2Meet, s2Join, s2Implication, s2Rank, s2Plus, s2Multiply]

/-- Theta identifies a6 with 1 and leaves the other elements of C singleton. -/
def s2Theta (x y : S2C8) : Prop :=
  x = y ∨ (x = a6 ∧ y = one) ∨ (x = one ∧ y = a6)

theorem s2_theta_is_equivalence : Equivalence s2Theta := by
  constructor
  · intro x
    exact Or.inl rfl
  · intro x y h
    rcases h with h | h | h
    · exact Or.inl h.symm
    · exact Or.inr (Or.inr ⟨h.2, h.1⟩)
    · exact Or.inr (Or.inl ⟨h.2, h.1⟩)
  · intro x y z hxy hyz
    cases x <;> cases y <;> cases z <;>
      simp_all [s2Theta, a6, one]

inductive S2Quotient where
  | c0 | c1 | c2 | c3 | c5 | c67
  deriving DecidableEq, Repr

open S2Quotient

def s2QuotientMap : S2C8 → S2Quotient
  | zero => c0
  | a1 => c1
  | a2 => c2
  | a3 => c3
  | a4 => c0 -- outside C; the map is only asserted to be a quotient map on C
  | a5 => c5
  | a6 | one => c67

def s2QuotientLift : S2Quotient → S2C8
  | c0 => zero
  | c1 => a1
  | c2 => a2
  | c3 => a3
  | c5 => a5
  | c67 => a6

theorem s2_quotient_map_lift (x : S2Quotient) :
    s2QuotientMap (s2QuotientLift x) = x := by
  cases x <;> rfl

theorem s2_theta_iff_same_quotient_class (x y : S2C8)
    (hx : s2InC x) (hy : s2InC y) :
    s2Theta x y ↔ s2QuotientMap x = s2QuotientMap y := by
  cases x <;> cases y <;> simp_all [s2InC, s2Theta, s2QuotientMap]

/-- Operations induced on the explicit six-class quotient. -/
def s2QMeet (x y : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Meet (s2QuotientLift x) (s2QuotientLift y))
def s2QJoin (x y : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Join (s2QuotientLift x) (s2QuotientLift y))
def s2QImplication (x y : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Implication (s2QuotientLift x) (s2QuotientLift y))
def s2QPlus (x y : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Plus (s2QuotientLift x) (s2QuotientLift y))
def s2QMultiply (x y : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Multiply (s2QuotientLift x) (s2QuotientLift y))
def s2QBox (x : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Box (s2QuotientLift x))
def s2QDiamond (x : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Diamond (s2QuotientLift x))
def s2QImplicit (x : S2Quotient) : S2Quotient :=
  s2QuotientMap (s2Implicit (s2QuotientLift x))

/-- The quotient projection respects the operations on the subalgebra C. -/
theorem s2_quotient_projection_respects :
    (∀ x y, s2InC x → s2InC y →
      s2QuotientMap (s2Meet x y) = s2QMeet (s2QuotientMap x) (s2QuotientMap y)) ∧
    (∀ x y, s2InC x → s2InC y →
      s2QuotientMap (s2Join x y) = s2QJoin (s2QuotientMap x) (s2QuotientMap y)) ∧
    (∀ x y, s2InC x → s2InC y →
      s2QuotientMap (s2Implication x y) = s2QImplication (s2QuotientMap x) (s2QuotientMap y)) ∧
    (∀ x y, s2InC x → s2InC y →
      s2QuotientMap (s2Plus x y) = s2QPlus (s2QuotientMap x) (s2QuotientMap y)) ∧
    (∀ x y, s2InC x → s2InC y →
      s2QuotientMap (s2Multiply x y) = s2QMultiply (s2QuotientMap x) (s2QuotientMap y)) ∧
    (∀ x, s2InC x → s2QuotientMap (s2Box x) = s2QBox (s2QuotientMap x)) ∧
    (∀ x, s2InC x → s2QuotientMap (s2Diamond x) = s2QDiamond (s2QuotientMap x)) ∧
    (∀ x, s2InC x → s2QuotientMap (s2Implicit x) = s2QImplicit (s2QuotientMap x)) := by
  constructor
  · intro x y hx hy; cases x <;> cases y <;> simp_all [s2InC, s2Meet, s2Rank, s2QuotientMap, s2QMeet, s2QuotientLift]
  constructor
  · intro x y hx hy; cases x <;> cases y <;> simp_all [s2InC, s2Join, s2Rank, s2QuotientMap, s2QJoin, s2QuotientLift]
  constructor
  · intro x y hx hy; cases x <;> cases y <;> simp_all [s2InC, s2Implication, s2Rank, s2QuotientMap, s2QImplication, s2QuotientLift]
  constructor
  · intro x y hx hy; cases x <;> cases y <;> simp_all [s2InC, s2Plus, s2QuotientMap, s2QPlus, s2QuotientLift]
  constructor
  · intro x y hx hy; cases x <;> cases y <;> simp_all [s2InC, s2Multiply, s2QuotientMap, s2QMultiply, s2QuotientLift]
  constructor
  · intro x hx; cases x <;> simp_all [s2InC, s2Box, s2QuotientMap, s2QBox, s2QuotientLift]
  constructor
  · intro x hx; cases x <;> simp_all [s2InC, s2Diamond, s2QuotientMap, s2QDiamond, s2QuotientLift]
  · intro x hx; cases x <;> simp_all [s2InC, s2Implicit, s2QuotientMap, s2QImplicit, s2QuotientLift]

/-- Theta compatibility on C is recorded operation by operation. -/
def s2UnaryRespects (f : S2C8 → S2C8) : Prop :=
  ∀ x y, s2InC x → s2InC y → s2Theta x y → s2Theta (f x) (f y)
def s2BinaryRespects (f : S2C8 → S2C8 → S2C8) : Prop :=
  ∀ x x' y y', s2InC x → s2InC x' → s2InC y → s2InC y' →
    s2Theta x x' → s2Theta y y' → s2Theta (f x y) (f x' y')

theorem s2BinaryRespects_of_projection
    (f : S2C8 → S2C8 → S2C8) (qf : S2Quotient → S2Quotient → S2Quotient)
    (hclosed : ∀ x y, s2InC x → s2InC y → s2InC (f x y))
    (hproj : ∀ x y, s2InC x → s2InC y →
      s2QuotientMap (f x y) = qf (s2QuotientMap x) (s2QuotientMap y)) :
    s2BinaryRespects f := by
  intro x x' y y' hx hx' hy hy' hxx' hyy'
  apply (s2_theta_iff_same_quotient_class (f x y) (f x' y')
    (hclosed x y hx hy) (hclosed x' y' hx' hy')).2
  rw [hproj x y hx hy, hproj x' y' hx' hy']
  have hqx := (s2_theta_iff_same_quotient_class x x' hx hx').1 hxx'
  have hqy := (s2_theta_iff_same_quotient_class y y' hy hy').1 hyy'
  exact (congrArg (fun q => qf q (s2QuotientMap y)) hqx).trans
    (congrArg (qf (s2QuotientMap x')) hqy)

theorem s2UnaryRespects_of_projection
    (f : S2C8 → S2C8) (qf : S2Quotient → S2Quotient)
    (hclosed : ∀ x, s2InC x → s2InC (f x))
    (hproj : ∀ x, s2InC x → s2QuotientMap (f x) = qf (s2QuotientMap x)) :
    s2UnaryRespects f := by
  intro x y hx hy hxy
  apply (s2_theta_iff_same_quotient_class (f x) (f y)
    (hclosed x hx) (hclosed y hy)).2
  rw [hproj x hx, hproj y hy]
  exact congrArg qf ((s2_theta_iff_same_quotient_class x y hx hy).1 hxy)

theorem s2_theta_is_congruence_on_C :
    Equivalence s2Theta ∧
    s2BinaryRespects s2Meet ∧ s2BinaryRespects s2Join ∧
    s2BinaryRespects s2Implication ∧ s2BinaryRespects s2Plus ∧
    s2BinaryRespects s2Multiply ∧ s2UnaryRespects s2Box ∧
    s2UnaryRespects s2Diamond ∧ s2UnaryRespects s2Implicit := by
  rcases s2_C_is_closed with ⟨hzero, hone, ha5, hunary, hbinary⟩
  rcases s2_quotient_projection_respects with
    ⟨hmeet, hjoin, himp, hplus, hmul, hbox, hdia, hf⟩
  have hMeet := s2BinaryRespects_of_projection s2Meet s2QMeet
    (fun x y hx hy => (hbinary x y hx hy).1)
    (fun x y hx hy => hmeet x y hx hy)
  have hJoin := s2BinaryRespects_of_projection s2Join s2QJoin
    (fun x y hx hy => (hbinary x y hx hy).2.1)
    (fun x y hx hy => hjoin x y hx hy)
  have hImp := s2BinaryRespects_of_projection s2Implication s2QImplication
    (fun x y hx hy => (hbinary x y hx hy).2.2.1)
    (fun x y hx hy => himp x y hx hy)
  have hPlus := s2BinaryRespects_of_projection s2Plus s2QPlus
    (fun x y hx hy => (hbinary x y hx hy).2.2.2.1)
    (fun x y hx hy => hplus x y hx hy)
  have hMul := s2BinaryRespects_of_projection s2Multiply s2QMultiply
    (fun x y hx hy => (hbinary x y hx hy).2.2.2.2)
    (fun x y hx hy => hmul x y hx hy)
  have hBox := s2UnaryRespects_of_projection s2Box s2QBox
    (fun x hx => (hunary x hx).1)
    (fun x hx => hbox x hx)
  have hDiamond := s2UnaryRespects_of_projection s2Diamond s2QDiamond
    (fun x hx => (hunary x hx).2.1)
    (fun x hx => hdia x hx)
  have hImplicit := s2UnaryRespects_of_projection s2Implicit s2QImplicit
    (fun x hx => (hunary x hx).2.2)
    (fun x hx => hf x hx)
  exact ⟨s2_theta_is_equivalence, hMeet, hJoin, hImp, hPlus, hMul,
    hBox, hDiamond, hImplicit⟩

/-- The restriction to C is essential: theta is not a congruence on all of A. -/
theorem s2_theta_not_congruence_on_A :
    s2Theta a6 one ∧
    ¬ s2Theta (s2Multiply a4 a6) (s2Multiply a4 one) := by
  constructor
  · exact Or.inr (Or.inl ⟨rfl, rfl⟩)
  · simp [s2Theta, s2Multiply]

def s2QPP (x y : S2Quotient) : Prop := ∃ z, s2QPlus x y = s2QDiamond z

def s2QPPDefined (x : S2Quotient) : S2Quotient :=
  match x with
  | c0 => c67
  | _ => c1

theorem s2_quotient_pp_iff_graph (x y : S2Quotient) :
    s2QPP x y ↔ y = s2QPPDefined x := by
  constructor
  · rintro ⟨z, h⟩
    cases x <;> cases y <;> cases z <;>
      simp [s2QPP, s2QPPDefined, s2QPlus, s2QDiamond, s2QuotientMap,
        s2QuotientLift, s2Plus, s2Diamond] at h ⊢
  · intro h
    subst y
    cases x with
    | c0 => exact ⟨c67, by decide⟩
    | c1 => exact ⟨c1, by decide⟩
    | c2 => exact ⟨c1, by decide⟩
    | c3 => exact ⟨c1, by decide⟩
    | c5 => exact ⟨c1, by decide⟩
    | c67 => exact ⟨c1, by decide⟩

theorem s2_quotient_pp_total_unique :
    ∀ x : S2Quotient, ∃ y : S2Quotient, s2QPP x y ∧
      ∀ z, s2QPP x z → z = y := by
  intro x
  refine ⟨s2QPPDefined x, (s2_quotient_pp_iff_graph x _).2 rfl, ?_⟩
  intro z hz
  exact (s2_quotient_pp_iff_graph x z).1 hz

/-- In Q, phi([0],y) selects [1]=[a6], while the inherited f selects [a3]. -/
theorem s2_quotient_obstruction :
    s2QPP (s2QuotientMap zero) (s2QuotientMap one) ∧
    s2QImplicit (s2QuotientMap zero) = s2QuotientMap a3 ∧
    s2QuotientMap one ≠ s2QuotientMap a3 := by
  constructor
  · exact (s2_quotient_pp_iff_graph c0 c67).2 rfl
  constructor
  · simp [s2QImplicit, s2QuotientMap, s2QuotientLift, s2Implicit]
  · simp [s2QuotientMap]

end ArtMatEngine
