/-!
Source-independent preservation core for primitive-positive formulas.

F2 models a pp formula as a finite conjunction of relational atoms and
variable equalities. Existential quantification is represented by the
witness-producing PPHolds predicate below: all variables in the assignment
are existentially supplied. The preservation theorem is parameterized by
the relation-preservation hypothesis, so no finite-model or geometric
assumption is hidden in the proof.
-/

namespace ArtMatEngine

def PPAssignment (m : Nat) (X : Type) := Fin m → X

/-- A relational atom over a finite list of variables. -/
inductive PPAtom (X : Type) (I : Type) (arity : I → Nat) (m : Nat) where
  | rel (symbol : I) (args : Fin (arity symbol) → Fin m)
  | eq (left right : Fin m)

/-- Re-index an atom along a map of its variables. -/
def PPAtom.map
    {X Y I : Type} {arity : I → Nat} {m n : Nat}
    (variableMap : Fin m → Fin n) :
    PPAtom X I arity m → PPAtom Y I arity n
  | .rel symbol args =>
      .rel symbol (fun slot => variableMap (args slot))
  | .eq left right =>
      .eq (variableMap left) (variableMap right)

/-- Interpretation of a relational atom in a structure on X. -/
def PPAtomHolds
    {X I : Type} {arity : I → Nat} {m : Nat}
    (relation : ∀ symbol, (Fin (arity symbol) → X) → Prop)
    (assignment : PPAssignment m X) :
    PPAtom X I arity m → Prop
  | .rel symbol args =>
      relation symbol (fun slot => assignment (args slot))
  | .eq left right =>
      assignment left = assignment right

/-- A finite conjunction of pp atoms. -/
def PPConjunctionHolds
    {X I : Type} {arity : I → Nat} {m : Nat}
    (relation : ∀ symbol, (Fin (arity symbol) → X) → Prop)
    (assignment : PPAssignment m X) :
    List (PPAtom X I arity m) → Prop
  | [] => True
  | atom :: rest =>
      PPAtomHolds relation assignment atom ∧
        PPConjunctionHolds relation assignment rest

/-- All variables of a finite pp conjunction are existentially quantified. -/
def PPHolds {m : Nat} {I X : Type}
    (atom : I → PPAssignment m X → Prop) : Prop :=
  ∃ assignment, ∀ i, atom i assignment

/-! A formula with explicit free and hidden variables.  Free variables are
parameters supplied by the caller; hidden variables are existentially chosen
for each such parameter assignment. -/
def PPExistsHolds {free hidden : Nat} {X : Type}
    (formula : (Fin free ⊕ Fin hidden → X) → Prop) : Prop :=
  ∀ freeAssignment : Fin free → X,
    ∃ hiddenAssignment : Fin hidden → X,
      formula (Sum.elim freeAssignment hiddenAssignment)

def PPExistsHoldsAt {free hidden : Nat} {X : Type}
    (freeAssignment : Fin free → X)
    (formula : (Fin free ⊕ Fin hidden → X) → Prop) : Prop :=
  ∃ hiddenAssignment : Fin hidden → X,
    formula (Sum.elim freeAssignment hiddenAssignment)

theorem pp_atom_holds_preserved
    {I X Y : Type} {arity : I → Nat} {m : Nat}
    (map : X → Y)
    (relationX : ∀ symbol, (Fin (arity symbol) → X) → Prop)
    (relationY : ∀ symbol, (Fin (arity symbol) → Y) → Prop)
    (hRelation : ∀ symbol values,
      relationX symbol values →
      relationY symbol (fun slot => map (values slot)))
    (assignment : PPAssignment m X)
    (atom : PPAtom X I arity m)
    (hAtom : PPAtomHolds relationX assignment atom) :
    PPAtomHolds relationY
      (fun v => map (assignment v))
      (PPAtom.map (fun v => v) atom) := by
  cases atom with
  | rel symbol args =>
      exact hRelation symbol
        (fun slot => assignment (args slot)) hAtom
  | eq left right =>
      exact congrArg map hAtom

/-- Each atom of a pp conjunction is preserved by a relation homomorphism. -/
theorem pp_conjunction_holds_preserved
    {I X Y : Type} {arity : I → Nat} {m : Nat}
    (map : X → Y)
    (relationX : ∀ symbol, (Fin (arity symbol) → X) → Prop)
    (relationY : ∀ symbol, (Fin (arity symbol) → Y) → Prop)
    (hRelation : ∀ symbol values,
      relationX symbol values →
      relationY symbol (fun slot => map (values slot)))
    (assignment : PPAssignment m X)
    (atoms : List (PPAtom X I arity m))
    (hAtoms : PPConjunctionHolds relationX assignment atoms) :
    PPConjunctionHolds relationY
      (fun v => map (assignment v))
      (atoms.map (PPAtom.map (fun v => v))) := by
  induction atoms with
  | nil =>
      trivial
  | cons atom rest ih =>
      constructor
      · exact pp_atom_holds_preserved map relationX relationY hRelation
          assignment atom hAtoms.1
      · exact ih hAtoms.2

/-- Abstract preservation theorem for an existential finite conjunction. -/
theorem pp_holds_preserved
    {m : Nat} {I X Y : Type} (map : X → Y)
    (atomX : I → PPAssignment m X → Prop)
    (atomY : I → PPAssignment m Y → Prop)
    (hAtom : ∀ i assignment, atomX i assignment →
      atomY i (fun v => map (assignment v)))
    (hSource : PPHolds atomX) :
    PPHolds atomY := by
  obtain ⟨assignment, hAssignment⟩ := hSource
  refine ⟨fun v => map (assignment v), ?_⟩
  intro i
  exact hAtom i assignment (hAssignment i)

/-- Preservation also holds with explicit free-variable parameters and
existential witnesses for the hidden variables. -/
theorem pp_exists_holds_preserved
    {free hidden : Nat} {X Y : Type} (map : X → Y)
    (formulaX : (Fin free ⊕ Fin hidden → X) → Prop)
    (formulaY : (Fin free ⊕ Fin hidden → Y) → Prop)
    (freeAssignment : Fin free → X)
    (hFormula : ∀ assignment, formulaX assignment →
      formulaY (fun v => map (assignment v)))
    (hSource : PPExistsHoldsAt freeAssignment formulaX) :
    PPExistsHoldsAt (fun v => map (freeAssignment v)) formulaY := by
  obtain ⟨hiddenAssignment, hFormulaX⟩ := hSource
  refine ⟨fun v => map (hiddenAssignment v), ?_⟩
  have hMapped :=
    hFormula (Sum.elim freeAssignment hiddenAssignment) hFormulaX
  have hEq :
      (fun v => map (Sum.elim freeAssignment hiddenAssignment v)) =
        Sum.elim (fun v => map (freeAssignment v))
          (fun v => map (hiddenAssignment v)) :=
    funext (fun v => by cases v <;> rfl)
  rw [← hEq]
  exact hMapped

end ArtMatEngine
