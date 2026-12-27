import ArtMatEngine.D1Examples
import ArtMatEngine.D3Laws

namespace ArtMatEngine

/-- The atom count of a three-atom subset is bounded by three. -/
example (bits : Fin 3 → Bool) : atomCount 3 bits ≤ 3 :=
  atomCount_le_size 3 bits

/-- Empty and full subsets are exactly the two atom-count boundary cases. -/
example (bits : Fin 3 → Bool) :
    atomCount 3 bits = 0 ↔ bits = emptyBits :=
  atomCount_eq_zero_iff 3 bits

example (bits : Fin 3 → Bool) :
    atomCount 3 bits = 3 ↔ bits = fullBits :=
  atomCount_eq_size_iff 3 bits

/-- A singleton is on the lower side of the k=1 threshold in A_3. -/
example : fKn 1 (some singleton0) = top := by
  have hcount : atomCount 3 singleton0 = 1 := by decide
  apply (fKn_intermediate_eq_top_iff singleton0 (by omega) (by omega)).mpr
  omega

/-- A two-atom subset is on the upper side of the k=1 threshold in A_3. -/
example : fKn 1 (some pair01) = e := by
  have hcount : atomCount 3 pair01 = 2 := by decide
  apply (fKn_intermediate_eq_e_iff pair01 (by omega) (by omega)).mpr
  omega

/-- The distinguished values remain separate boundary cases. -/
example : fKn 1 (bottom : A 3) = top := fKn_bottom
example : fKn 1 (e : A 3) = top := fKn_e
example : fKn 1 (top : A 3) = top := fKn_top

/-- The full carrier theorem covers both powerset values and fresh TOP. -/
example (x : A 3) :
    fKn 1 x = top ↔
      x = top ∨ ∃ bits : Fin 3 → Bool,
        x = some bits ∧ (atomCount 3 bits ≤ 1 ∨ atomCount 3 bits = 3) :=
  fKn_eq_top_iff x

example (x : A 3) :
    fKn 1 x = e ↔
      ∃ bits : Fin 3 → Bool,
        x = some bits ∧ 1 < atomCount 3 bits ∧ atomCount 3 bits < 3 :=
  fKn_eq_e_iff x

/-- The source-valid parameter range has the precise intermediate split. -/
example (bits : Fin 3 → Bool) (hpositive : 0 < atomCount 3 bits)
    (hproper : atomCount 3 bits < 3) :
    (fKn 1 (some bits) = top ↔ atomCount 3 bits ≤ 1) ∧
    (fKn 1 (some bits) = e ↔ 1 < atomCount 3 bits) := by
  exact fKn_intermediate_characterization ⟨by omega, by omega, by omega⟩
    bits hpositive hproper

end ArtMatEngine
