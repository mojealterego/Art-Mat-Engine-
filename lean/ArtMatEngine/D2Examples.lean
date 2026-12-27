import ArtMatEngine.D2Laws

namespace ArtMatEngine

example (x y z : A 3) : le (meet x z) y ↔ le z (implication x y) :=
  heyting_adjunction x y z

example (x y : A 3) : le (meet x y) x ∧ le y (join x y) := by
  exact ⟨meet_le_left x y, le_join_right x y⟩

end ArtMatEngine
