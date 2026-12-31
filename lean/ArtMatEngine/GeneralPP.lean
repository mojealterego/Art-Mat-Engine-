/-!
Source-independent core of preservation for primitive-positive formulas.
The formula represented here is a finite conjunction of atomic predicates
with all variables existentially quantified. Equality can be included as an
ordinary atomic predicate when the target map preserves it.
-/

namespace ArtMatEngine

def PPAssignment (m : Nat) (X : Type) := Fin m → X

def PPHolds {m : Nat} {I X : Type} (atom : I → PPAssignment m X → Prop) : Prop :=
  ∃ assignment, ∀ i, atom i assignment

theorem pp_holds_preserved
    {m I X Y : Type} (map : X → Y)
    (atomX : I → PPAssignment m X → Prop)
    (atomY : I → PPAssignment m Y → Prop)
    (hAtom : ∀ i assignment, atomX i assignment →
      atomY i (fun variable => map (assignment variable)))
    (hSource : PPHolds atomX) :
    PPHolds atomY := by
  obtain ⟨assignment, hAssignment⟩ := hSource
  refine ⟨fun variable => map (assignment variable), ?_⟩
  intro i
  exact hAtom i assignment (hAssignment i)

end ArtMatEngine
