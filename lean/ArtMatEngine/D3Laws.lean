import ArtMatEngine.D2Laws
import ArtMatEngine.ImplicitOperations

namespace ArtMatEngine

/-- The number of selected atoms never exceeds the size of the atom set. -/
theorem atomCount_le_size (n : Nat) (bits : Fin n → Bool) :
    atomCount n bits ≤ n := by
  induction n with
  | zero => simp [atomCount]
  | succ n ih =>
      have htail := ih (fun i => bits i.succ)
      simp only [atomCount]
      cases hbit : bits 0 <;> simp [hbit] <;> omega

/-- A subset has zero atoms exactly when its characteristic function is empty. -/
theorem atomCount_eq_zero_iff (n : Nat) (bits : Fin n → Bool) :
    atomCount n bits = 0 ↔ bits = emptyBits := by
  induction n with
  | zero =>
      constructor
      · intro _
        funext i
        exact Fin.elim0 i
      · intro _
        simp [atomCount]
  | succ n ih =>
      constructor
      · intro hcount
        have hhead : bits 0 = false := by
          cases hbit : bits 0 with
          | false => rfl
          | true => simp [atomCount, hbit] at hcount
        have htail : atomCount n (fun i => bits i.succ) = 0 := by
          simpa [atomCount, hhead] using hcount
        have htailEq := (ih (fun i => bits i.succ)).mp htail
        funext i
        refine Fin.cases ?_ ?_ i
        · simpa [emptyBits] using hhead
        · intro j
          simpa [emptyBits] using congrFun htailEq j
      · intro hbits
        subst bits
        exact atomCount_emptyBits (Nat.succ n)

/-- A subset has all n atoms exactly when its characteristic function is full. -/
theorem atomCount_eq_size_iff (n : Nat) (bits : Fin n → Bool) :
    atomCount n bits = n ↔ bits = fullBits := by
  induction n with
  | zero =>
      constructor
      · intro _
        funext i
        exact Fin.elim0 i
      · intro _
        simp [atomCount]
  | succ n ih =>
      constructor
      · intro hcount
        have hhead : bits 0 = true := by
          cases hbit : bits 0 with
          | true => rfl
          | false =>
              have htailBound := atomCount_le_size n (fun i => bits i.succ)
              simp [atomCount, hbit] at hcount
              omega
        have htailCount : atomCount n (fun i => bits i.succ) = n := by
          simp [atomCount, hhead] at hcount
          omega
        have htailEq := (ih (fun i => bits i.succ)).mp htailCount
        funext i
        refine Fin.cases ?_ ?_ i
        · simpa [fullBits] using hhead
        · intro j
          simpa [fullBits] using congrFun htailEq j
      · intro hbits
        subst bits
        exact atomCount_fullBits (Nat.succ n)

/-- On a proper nonempty subset, f_{k,n} is TOP exactly at the lower threshold. -/
theorem fKn_intermediate_eq_top_iff {n k : Nat} (bits : Fin n → Bool)
    (hpositive : 0 < atomCount n bits) (hproper : atomCount n bits < n) :
    fKn k (some bits) = top ↔ atomCount n bits ≤ k := by
  have hzero : atomCount n bits ≠ 0 := Nat.ne_of_gt hpositive
  have hfull : atomCount n bits ≠ n := Nat.ne_of_lt hproper
  simp [fKn, top, hzero, hfull]

/-- On a proper nonempty subset, f_{k,n} is e exactly above the threshold. -/
theorem fKn_intermediate_eq_e_iff {n k : Nat} (bits : Fin n → Bool)
    (hpositive : 0 < atomCount n bits) (hproper : atomCount n bits < n) :
    fKn k (some bits) = e ↔ k < atomCount n bits := by
  have hzero : atomCount n bits ≠ 0 := Nat.ne_of_gt hpositive
  have hfull : atomCount n bits ≠ n := Nat.ne_of_lt hproper
  simp [fKn, e, top, hzero, hfull, Nat.not_le]

/-- D3's complete threshold split for every intermediate powerset element. -/
theorem fKn_intermediate_characterization {n k : Nat}
    (hparameters : validParameters n k) (bits : Fin n → Bool)
    (hpositive : 0 < atomCount n bits) (hproper : atomCount n bits < n) :
    (fKn k (some bits) = top ↔ atomCount n bits ≤ k) ∧
    (fKn k (some bits) = e ↔ k < atomCount n bits) := by
  rcases hparameters with ⟨_hn, _hkPositive, _hkBelowN⟩
  exact ⟨fKn_intermediate_eq_top_iff bits hpositive hproper,
    fKn_intermediate_eq_e_iff bits hpositive hproper⟩


/-- On every powerset element, TOP is characterized by the lower threshold
or by the full-subset boundary case. -/
theorem fKn_subset_eq_top_iff {n k : Nat} (bits : Fin n → Bool) :
    fKn k (some bits) = top ↔
      atomCount n bits ≤ k ∨ atomCount n bits = n := by
  by_cases hfull : atomCount n bits = n
  · simp [fKn, top, hfull]
  · by_cases hempty : atomCount n bits = 0
    · have hthreshold : atomCount n bits ≤ k := by omega
      simp [fKn, top, hfull, hempty, hthreshold]
    · simp [fKn, top, hfull, hempty]

/-- On every powerset element, e is characterized by a strict threshold
crossing before the full-subset boundary. -/
theorem fKn_subset_eq_e_iff {n k : Nat} (bits : Fin n → Bool) :
    fKn k (some bits) = e ↔
      k < atomCount n bits ∧ atomCount n bits < n := by
  have hbound := atomCount_le_size n bits
  by_cases hfull : atomCount n bits = n
  · simp [fKn, e, top, hfull]
  · by_cases hempty : atomCount n bits = 0
    · simp [fKn, e, top, hfull, hempty]
    · simp [fKn, e, top, hfull, hempty, Nat.not_le]
      omega

/-- Full-carrier TOP characterization, including the fresh greatest element. -/
theorem fKn_eq_top_iff {n k : Nat} (x : A n) :
    fKn k x = top ↔
      x = top ∨ ∃ bits : Fin n → Bool,
        x = some bits ∧
          (atomCount n bits ≤ k ∨ atomCount n bits = n) := by
  cases x with
  | none =>
      constructor
      · intro _
        exact Or.inl rfl
      · intro hcase
        rcases hcase with htop | ⟨bits, hsame, _hcount⟩
        · cases htop
          rfl
        · cases hsame
  | some bits =>
      constructor
      · intro hvalue
        exact Or.inr ⟨bits, rfl,
          (fKn_subset_eq_top_iff bits).mp hvalue⟩
      · intro hcase
        rcases hcase with htop | ⟨other, hsame, hcount⟩
        · cases htop
        · cases hsame
          exact (fKn_subset_eq_top_iff bits).mpr hcount

/-- Full-carrier e characterization; the fresh TOP and both endpoints are
excluded by the strict atom-count bounds. -/
theorem fKn_eq_e_iff {n k : Nat} (x : A n) :
    fKn k x = e ↔
      ∃ bits : Fin n → Bool,
        x = some bits ∧ k < atomCount n bits ∧ atomCount n bits < n := by
  cases x with
  | none =>
      constructor
      · intro hvalue
        cases hvalue
      · rintro ⟨bits, hsame, _hcount⟩
        cases hsame
  | some bits =>
      constructor
      · intro hvalue
        exact ⟨bits, rfl, (fKn_subset_eq_e_iff bits).mp hvalue⟩
      · rintro ⟨other, hsame, hcount⟩
        cases hsame
        exact (fKn_subset_eq_e_iff bits).mpr hcount

end ArtMatEngine
