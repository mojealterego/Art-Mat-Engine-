import ArtMatEngine.FiniteHeyting

namespace ArtMatEngine

theorem le_refl {n : Nat} (x : A n) : le x x := by
  cases x <;> simp [le]

theorem le_antisymm {n : Nat} {x y : A n} (hxy : le x y) (hyx : le y x) : x = y := by
  cases x with
  | none =>
      cases y with
      | none => rfl
      | some ys => exact False.elim hxy
  | some xs =>
      cases y with
      | none => exact False.elim hyx
      | some ys =>
          apply congrArg some
          funext i
          cases hx : xs i <;> cases hy : ys i <;> simp_all [le]

theorem le_trans {n : Nat} {x y z : A n} (hxy : le x y) (hyz : le y z) : le x z := by
  cases x with
  | none =>
      cases y with
      | none =>
          cases z with
          | none => simp [le]
          | some zs => exact False.elim hyz
      | some ys => exact False.elim hxy
  | some xs =>
      cases y with
      | none =>
          cases z with
          | none => simp [le]
          | some zs => exact False.elim hyz
      | some ys =>
          cases z with
          | none => simp [le]
          | some zs =>
              intro i hxi
              exact hyz i (hxy i hxi)

theorem meet_assoc {n : Nat} (a b c : A n) :
    meet (meet a b) c = meet a (meet b c) := by
  cases a with
  | none => cases b <;> cases c <;> simp [meet]
  | some aa =>
      cases b with
      | none => cases c <;> simp [meet]
      | some bb =>
          cases c with
          | none => simp [meet]
          | some cc =>
              change some (fun i => (aa i && bb i) && cc i) =
                some (fun i => aa i && (bb i && cc i))
              apply congrArg some
              funext i
              cases aa i <;> cases bb i <;> cases cc i <;> rfl

theorem join_assoc {n : Nat} (a b c : A n) :
    join (join a b) c = join a (join b c) := by
  cases a with
  | none => cases b <;> cases c <;> simp [join]
  | some aa =>
      cases b with
      | none => cases c <;> simp [join]
      | some bb =>
          cases c with
          | none => simp [join]
          | some cc =>
              change some (fun i => (aa i || bb i) || cc i) =
                some (fun i => aa i || (bb i || cc i))
              apply congrArg some
              funext i
              cases aa i <;> cases bb i <;> cases cc i <;> rfl

theorem meet_comm {n : Nat} (a b : A n) : meet a b = meet b a := by
  cases a with
  | none => cases b <;> simp [meet]
  | some aa =>
      cases b with
      | none => simp [meet]
      | some bb =>
          change some (fun i => aa i && bb i) = some (fun i => bb i && aa i)
          apply congrArg some
          funext i
          cases aa i <;> cases bb i <;> rfl

theorem join_comm {n : Nat} (a b : A n) : join a b = join b a := by
  cases a with
  | none => cases b <;> simp [join]
  | some aa =>
      cases b with
      | none => simp [join]
      | some bb =>
          change some (fun i => aa i || bb i) = some (fun i => bb i || aa i)
          apply congrArg some
          funext i
          cases aa i <;> cases bb i <;> rfl

theorem meet_idem {n : Nat} (a : A n) : meet a a = a := by
  cases a with
  | none => rfl
  | some aa =>
      change some (fun i => aa i && aa i) = some aa
      apply congrArg some
      funext i
      cases aa i <;> rfl

theorem join_idem {n : Nat} (a : A n) : join a a = a := by
  cases a with
  | none => rfl
  | some aa =>
      change some (fun i => aa i || aa i) = some aa
      apply congrArg some
      funext i
      cases aa i <;> rfl

theorem meet_absorb {n : Nat} (a b : A n) : meet a (join a b) = a := by
  cases a with
  | none => simp [meet, join]
  | some aa =>
      cases b with
      | none => simp [meet, join]
      | some bb =>
          change some (fun i => aa i && (aa i || bb i)) = some aa
          apply congrArg some
          funext i
          cases aa i <;> cases bb i <;> rfl

theorem join_absorb {n : Nat} (a b : A n) : join a (meet a b) = a := by
  cases a with
  | none => simp [meet, join]
  | some aa =>
      cases b with
      | none => simp [meet, join]
      | some bb =>
          change some (fun i => aa i || (aa i && bb i)) = some aa
          apply congrArg some
          funext i
          cases aa i <;> cases bb i <;> rfl

theorem meet_distrib_join {n : Nat} (a b c : A n) :
    meet a (join b c) = join (meet a b) (meet a c) := by
  cases a with
  | none => cases b <;> cases c <;> simp [meet, join]
  | some aa =>
      cases b with
      | none =>
          cases c with
          | none => simp [meet, join]
          | some cc =>
              change some aa = some (fun i => aa i || (aa i && cc i))
              apply congrArg some
              funext i
              cases aa i <;> cases cc i <;> rfl
      | some bb =>
          cases c with
          | none =>
              change some aa = some (fun i => (aa i && bb i) || aa i)
              apply congrArg some
              funext i
              cases aa i <;> cases bb i <;> rfl
          | some cc =>
              change some (fun i => aa i && (bb i || cc i)) =
                some (fun i => (aa i && bb i) || (aa i && cc i))
              apply congrArg some
              funext i
              cases aa i <;> cases bb i <;> cases cc i <;> rfl

theorem join_distrib_meet {n : Nat} (a b c : A n) :
    join a (meet b c) = meet (join a b) (join a c) := by
  cases a with
  | none => cases b <;> cases c <;> simp [meet, join]
  | some aa =>
      cases b with
      | none =>
          cases c with
          | none => simp [meet, join]
          | some cc =>
              simp [meet, join]
      | some bb =>
          cases c with
          | none => simp [meet, join]
          | some cc =>
              change some (fun i => aa i || (bb i && cc i)) =
                some (fun i => (aa i || bb i) && (aa i || cc i))
              apply congrArg some
              funext i
              cases aa i <;> cases bb i <;> cases cc i <;> rfl

theorem le_meet_iff {n : Nat} (x y z : A n) :
    le x (meet y z) ↔ le x y ∧ le x z := by
  cases x with
  | none => cases y <;> cases z <;> simp [meet, le]
  | some xs =>
      cases y with
      | none => cases z <;> simp [meet, le]
      | some ys =>
          cases z with
          | none => simp [meet, le]
          | some zs =>
              change (∀ i, xs i = true → (ys i && zs i) = true) ↔
                (∀ i, xs i = true → ys i = true) ∧ (∀ i, xs i = true → zs i = true)
              constructor
              · intro h
                constructor
                · intro i hx
                  have hp : ys i = true ∧ zs i = true := by
                    simpa [Bool.and_eq_true] using h i hx
                  exact hp.1
                · intro i hx
                  have hp : ys i = true ∧ zs i = true := by
                    simpa [Bool.and_eq_true] using h i hx
                  exact hp.2
              · rintro ⟨hxy, hxz⟩ i hx
                simpa [Bool.and_eq_true] using And.intro (hxy i hx) (hxz i hx)

theorem join_le_iff {n : Nat} (x y z : A n) :
    le (join x y) z ↔ le x z ∧ le y z := by
  cases x with
  | none => cases y <;> cases z <;> simp [join, le]
  | some xs =>
      cases y with
      | none => cases z <;> simp [join, le]
      | some ys =>
          cases z with
          | none => simp [join, le]
          | some zs =>
              change (∀ i, (xs i || ys i) = true → zs i = true) ↔
                (∀ i, xs i = true → zs i = true) ∧ (∀ i, ys i = true → zs i = true)
              constructor
              · intro h
                constructor
                · intro i hx
                  apply h i
                  simp [hx]
                · intro i hy
                  apply h i
                  simp [hy]
              · rintro ⟨hx, hy⟩ i hor
                have hor' : xs i = true ∨ ys i = true := by
                  simpa [Bool.or_eq_true] using hor
                rcases hor' with hx' | hy'
                · exact hx i hx'
                · exact hy i hy'

theorem meet_le_left {n : Nat} (x y : A n) : le (meet x y) x :=
  ((le_meet_iff (meet x y) x y).mp (le_refl _)).1

theorem meet_le_right {n : Nat} (x y : A n) : le (meet x y) y :=
  ((le_meet_iff (meet x y) x y).mp (le_refl _)).2

theorem le_join_left {n : Nat} (x y : A n) : le x (join x y) :=
  ((join_le_iff x y (join x y)).mp (le_refl _)).1

theorem le_join_right {n : Nat} (x y : A n) : le y (join x y) :=
  ((join_le_iff x y (join x y)).mp (le_refl _)).2

@[simp] theorem meet_bottom_left {n : Nat} (x : A n) : meet bottom x = bottom := by
  cases x with
  | none => rfl
  | some xs =>
      change some (fun i => false && xs i) = some emptyBits
      apply congrArg some
      funext i
      simp [emptyBits]

@[simp] theorem join_top_left {n : Nat} (x : A n) : join top x = top := by
  cases x <;> rfl

@[simp] theorem meet_top_right {n : Nat} (x : A n) : meet x top = x := by
  cases x <;> rfl

@[simp] theorem join_bottom_right {n : Nat} (x : A n) : join x bottom = x := by
  cases x with
  | none => rfl
  | some xs =>
      change some (fun i => xs i || false) = some xs
      apply congrArg some
      funext i
      cases xs i <;> rfl

@[simp] theorem meet_bottom_right {n : Nat} (x : A n) : meet x bottom = bottom := by
  rw [meet_comm]
  exact meet_bottom_left x

@[simp] theorem join_top_right {n : Nat} (x : A n) : join x top = top := by
  rw [join_comm]
  exact join_top_left x

theorem bool_heyting_residuation (a b c : Bool) :
    (((a && c) = true) → b = true) ↔ ((c = true) → ((!a || b) = true)) := by
  cases a <;> cases b <;> cases c <;> simp

theorem subset_heyting_residuation {n : Nat}
    (xs ys zs : Fin n → Bool) :
    (∀ i, (xs i && zs i) = true → ys i = true) ↔
      (∀ i, zs i = true → (!xs i || ys i) = true) := by
  constructor
  · intro h i hz
    exact ((bool_heyting_residuation (xs i) (ys i) (zs i)).mp (h i)) hz
  · intro h i hand
    exact ((bool_heyting_residuation (xs i) (ys i) (zs i)).mpr (h i)) hand

theorem heyting_adjunction {n : Nat} (x y z : A n) :
    le (meet x z) y ↔ le z (implication x y) := by
  cases x with
  | none => cases y <;> cases z <;> simp [meet, implication, le]
  | some xs =>
      cases y with
      | none => cases z <;> simp [meet, implication, le]
      | some ys =>
          cases z with
          | none =>
              cases htest : subsetTest xs ys with
              | true =>
                  have hxy := (subsetTest_eq_true_iff xs ys).mp htest
                  constructor
                  · intro _
                    simp [implication, le, htest]
                  · intro _
                    exact hxy
              | false =>
                  have hnot : ¬ le (meet (some xs) none) (some ys) := by
                    intro hleft
                    change ∀ i, xs i = true → ys i = true at hleft
                    have htrue := (subsetTest_eq_true_iff xs ys).mpr hleft
                    rw [htest] at htrue
                    contradiction
                  constructor
                  · intro hleft
                    exact False.elim (hnot hleft)
                  · intro hright
                    simp [implication, le, htest] at hright
          | some zs =>
              cases htest : subsetTest xs ys with
              | true =>
                  have hxy := (subsetTest_eq_true_iff xs ys).mp htest
                  have hmeet : ∀ i, (xs i && zs i) = true → ys i = true := by
                    intro i hi
                    by_cases hx : xs i = true
                    · exact hxy i hx
                    · simp [hx] at hi
                  constructor
                  · intro _
                    simp [implication, le, htest]
                  · intro _
                    simpa [meet, le] using hmeet
              | false =>
                  simpa [meet, implication, le, htest] using
                    (subset_heyting_residuation xs ys zs)

end ArtMatEngine
