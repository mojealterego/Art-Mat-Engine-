import ArtMatEngine.Section2

namespace ArtMatEngine

/-!
Section 3 formalization boundary.

The addendum's no-simple-Beth-companion argument uses published results
(Claim 3.21, Corollary 3.8, Theorem 3.9) and the base paper's Theorem 11.7,
Proposition 10.22(ii), and Definition 3.5(i). This module formalizes the
automorphism/naturality inference and the five-element A2 contradiction.
It does not re-prove those external model-theoretic results.
-/

/-- A uniquely defined unary operation commutes with every map preserving
its defining relation. This is the automorphism/naturality step for
pp-definable operations. -/
theorem uniquely_defined_operation_commutes
    {X : Type} (sigma : X → X) (R : X → X → Prop) (g : X → X)
    (hPreserves : ∀ x y, R x y → R (sigma x) (sigma y))
    (hGraph : ∀ x y, R x y ↔ y = g x) :
    ∀ x, g (sigma x) = sigma (g x) := by
  intro x
  have hDefined : R x (g x) := (hGraph x (g x)).2 rfl
  have hTransported : R (sigma x) (sigma (g x)) :=
    hPreserves x (g x) hDefined
  exact ((hGraph (sigma x) (sigma (g x))).1 hTransported).symm

/-- The five-element Heyting reduct A2: bottom, two atoms, their join e,
and a fresh greatest element top. -/
inductive S3A2 where
  | botA2 | atomA2 | negAtomA2 | fullA2 | topA2
  deriving DecidableEq, Repr

def s3Meet : S3A2 → S3A2 → S3A2
  | .botA2, _ | _, .botA2 => .botA2
  | .topA2, y => y
  | x, .topA2 => x
  | .fullA2, y => y
  | x, .fullA2 => x
  | .atomA2, .negAtomA2 | .negAtomA2, .atomA2 => .botA2
  | .atomA2, .atomA2 => .atomA2
  | .negAtomA2, .negAtomA2 => .negAtomA2

def s3Join : S3A2 → S3A2 → S3A2
  | .topA2, _ | _, .topA2 => .topA2
  | .botA2, y => y
  | x, .botA2 => x
  | .fullA2, _ | _, .fullA2 => .fullA2
  | .atomA2, .negAtomA2 | .negAtomA2, .atomA2 => .fullA2
  | .atomA2, .atomA2 => .atomA2
  | .negAtomA2, .negAtomA2 => .negAtomA2

/-- Heyting implication on A2, including the fresh-top extension. -/
def s3Implication : S3A2 → S3A2 → S3A2
  | .topA2, y => y
  | _, .topA2 => .topA2
  | .botA2, _ => .topA2
  | .atomA2, .botA2 => .negAtomA2
  | .atomA2, .negAtomA2 => .negAtomA2
  | .atomA2, .atomA2 => .topA2
  | .atomA2, .fullA2 => .topA2
  | .negAtomA2, .botA2 => .atomA2
  | .negAtomA2, .atomA2 => .atomA2
  | .negAtomA2, .negAtomA2 => .topA2
  | .negAtomA2, .fullA2 => .topA2
  | .fullA2, .botA2 => .botA2
  | .fullA2, .atomA2 => .atomA2
  | .fullA2, .negAtomA2 => .negAtomA2
  | .fullA2, .fullA2 => .topA2

/-- Boolean decision procedure for the order on A2. -/
def s3LeB : S3A2 → S3A2 → Bool
  | .botA2, _ => true
  | _, .topA2 => true
  | .topA2, _ => false
  | .atomA2, .atomA2 | .atomA2, .fullA2 => true
  | .negAtomA2, .negAtomA2 | .negAtomA2, .fullA2 => true
  | .fullA2, .fullA2 => true
  | _, _ => false

/-- The five-element structure satisfies the Heyting adjunction. -/
theorem s3_heyting_adjunction (x y z : S3A2) :
    s3LeB (s3Meet x z) y = true ↔ s3LeB z (s3Implication x y) = true := by
  cases x <;> cases y <;> cases z <;> simp [s3LeB, s3Meet, s3Implication]

/-- The atom-swap automorphism of the A2 Heyting reduct. -/
def s3Sigma : S3A2 → S3A2
  | .botA2 => .botA2
  | .atomA2 => .negAtomA2
  | .negAtomA2 => .atomA2
  | .fullA2 => .fullA2
  | .topA2 => .topA2

theorem s3_sigma_involutive (x : S3A2) : s3Sigma (s3Sigma x) = x := by
  cases x <;> rfl

theorem s3_sigma_fixes_bounds :
    s3Sigma .botA2 = .botA2 ∧
    s3Sigma .fullA2 = .fullA2 ∧
    s3Sigma .topA2 = .topA2 := by
  exact ⟨rfl, rfl, rfl⟩

theorem s3_sigma_swaps_atoms :
    s3Sigma .atomA2 = .negAtomA2 ∧
    s3Sigma .negAtomA2 = .atomA2 := by
  exact ⟨rfl, rfl⟩

theorem s3_sigma_preserves_heyting_signature :
    (∀ x y, s3Sigma (s3Meet x y) = s3Meet (s3Sigma x) (s3Sigma y)) ∧
    (∀ x y, s3Sigma (s3Join x y) = s3Join (s3Sigma x) (s3Sigma y)) ∧
    (∀ x y, s3Sigma (s3Implication x y) =
      s3Implication (s3Sigma x) (s3Sigma y)) ∧
    s3Sigma .botA2 = .botA2 ∧ s3Sigma .fullA2 = .fullA2 ∧
    s3Sigma .topA2 = .topA2 := by
  constructor
  · intro x y
    cases x <;> cases y <;> rfl
  constructor
  · intro x y
    cases x <;> cases y <;> rfl
  constructor
  · intro x y
    cases x <;> cases y <;> simp [s3Sigma, s3Implication]
  · exact ⟨rfl, rfl, rfl⟩

/-- The transported values from Corollary 3.8 are incompatible with
naturality under the A2 atom-swap automorphism. -/
theorem s3_naturality_contradiction
    (g : S3A2 → S3A2)
    (hNatural : ∀ x, g (s3Sigma x) = s3Sigma (g x))
    (hAtom : g .atomA2 = .topA2)
    (hNegAtom : g .negAtomA2 = .fullA2) : False := by
  have hAtAtom := hNatural .atomA2
  rw [s3_sigma_swaps_atoms.1, hAtom, s3_sigma_fixes_bounds.2.2] at hAtAtom
  have hImpossible : S3A2.fullA2 = S3A2.topA2 := hNegAtom.symm.trans hAtAtom
  cases hImpossible

/-- Conditional Section 3 obstruction. The graph-preservation premise is
the formal interface to the paper's pp-operation hypothesis; the transported
values are the finite consequences supplied by Corollary 3.8. -/
theorem s3_no_pp_operation_with_corollary_values
    (R : S3A2 → S3A2 → Prop) (g : S3A2 → S3A2)
    (hPreserves : ∀ x y, R x y → R (s3Sigma x) (s3Sigma y))
    (hGraph : ∀ x y, R x y ↔ y = g x)
    (hAtom : g .atomA2 = .topA2)
    (hNegAtom : g .negAtomA2 = .fullA2) : False := by
  have hNatural := uniquely_defined_operation_commutes s3Sigma R g hPreserves hGraph
  exact s3_naturality_contradiction g hNatural hAtom hNegAtom

end ArtMatEngine
