import ArtMatEngine.ImplicitOperations

namespace ArtMatEngine

/-- A concrete singleton subset of the three-atom carrier. -/
def singleton0 : Fin 3 → Bool := fun i => if i.val = 0 then true else false

/-- A concrete two-atom subset of the three-atom carrier. -/
def pair01 : Fin 3 → Bool := fun i => if i.val < 2 then true else false

example : atomCount 3 singleton0 = 1 := by
  decide

example : atomCount 3 pair01 = 2 := by
  decide

example : fKn 1 (some singleton0) = top := by
  simp [fKn, singleton0, atomCount, top]

example : fKn 1 (some pair01) = e := by
  apply congrArg some
  funext i
  rfl

example : fKn 1 (bottom : A 3) = top := by
  simp

example : fKn 1 (e : A 3) = top := by
  simp

example : fKn 1 (top : A 3) = top := by
  simp

end ArtMatEngine
