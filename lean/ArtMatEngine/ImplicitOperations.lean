import ArtMatEngine.FiniteHeyting

/- The finite implicit-operation family f_{k,n}, as characterized in the
Art-Mat-Engine research addendum. The theorem's intended parameter range is
`n >= 3` and `1 <= k < n`; the function is total outside that range as well,
but mathematical claims about the paper's family are stated under that guard.
-/
namespace ArtMatEngine

/-- Parameter range in which the source defines f_{k,n}. -/
def validParameters (n k : Nat) : Prop := 3 ≤ n ∧ 1 ≤ k ∧ k < n

/--
For x = 0, e or TOP, return TOP. For an intermediate subset x, return TOP
when at most k atoms lie below x, and e otherwise.
-/
def fKn {n : Nat} (k : Nat) : A n → A n
  | none => none
  | some bits =>
      let count := atomCount n bits
      if count = 0 ∨ count = n then none
      else if count ≤ k then none
      else some fullBits

/-- The distinguished values 0, e and TOP all map to TOP. -/
@[simp] theorem fKn_top {n k : Nat} : fKn k (top : A n) = top := rfl

@[simp] theorem fKn_bottom {n k : Nat} : fKn k (bottom : A n) = top := by
  simp [fKn, bottom, top]

@[simp] theorem fKn_e {n k : Nat} : fKn k (e : A n) = top := by
  simp [fKn, e, top]

end ArtMatEngine
