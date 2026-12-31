/-!
General, source-independent proof lemmas for the former C5 literature boundary.
This file contains no algebra-specific assumptions and no imported external
theory. It proves the naturality rule for a uniquely defined unary operation
under two possibly different maps transporting its graph.
-/

namespace ArtMatEngine

theorem graph_unique_transport
    {X : Type} (sigma tau : X → X) (R : X → X → Prop) (g : X → X)
    (hPreserves : ∀ x y, R x y → R (sigma x) (tau y))
    (hGraph : ∀ x y, R x y ↔ y = g x) :
    ∀ x, g (sigma x) = tau (g x) := by
  intro x
  have hDefined : R x (g x) := (hGraph x (g x)).2 rfl
  have hTransported : R (sigma x) (tau (g x)) := hPreserves x (g x) hDefined
  exact ((hGraph (sigma x) (tau (g x))).1 hTransported).symm

theorem graph_unique_transport_self
    {X : Type} (sigma : X → X) (R : X → X → Prop) (g : X → X)
    (hPreserves : ∀ x y, R x y → R (sigma x) (sigma y))
    (hGraph : ∀ x y, R x y ↔ y = g x) :
    ∀ x, g (sigma x) = sigma (g x) := by
  exact graph_unique_transport sigma sigma R g hPreserves hGraph

end ArtMatEngine
