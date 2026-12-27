# Lean 4 formalization — D1–D3

## Scope

D1 introduces an independently compilable Lean 4 model of the finite algebras A_n and the implicit operations f_{k,n}. The implementation is in `lean/ArtMatEngine/`.

## Carrier representation

The carrier is `A n := Option (Fin n → Bool)`. Each `some bits` is the characteristic function of a subset of the n-element atom set. `none` is a fresh element above every subset. Thus the paper's full powerset element is `e := some (fun _ => true)`, while the lattice greatest element is `top := none`; these are definitionally distinct constructors.

The representation deliberately uses only Lean core. `atomCount` recursively counts true coordinates. The empty/full characteristic functions have separately proved atom-count boundary lemmas. `subsetTest` decides inclusion by a finite pointwise predicate and `subsetTest_eq_true_iff` proves that this is exactly subset inclusion. This avoids an unpinned Mathlib dependency and permits an offline Lake build once Lean 4.19.0 is installed.

## Operations

- Order is subset inclusion on the powerset part, with the fresh top greatest.
- Meet is set intersection; meet with the fresh top is the other operand.
- Join is set union; join with the fresh top is the fresh top.
- Implication is the Heyting implication on the powerset part, extended by `TOP → y = y` and `x → TOP = TOP`.
- Negation is implication into bottom.
- `fKn k` maps 0, e and TOP to TOP; for an intermediate subset it returns TOP when its atom count is at most k, and e otherwise. The source's parameter domain is recorded as `validParameters n k := 3 ≤ n ∧ 1 ≤ k ∧ k < n`.

## D1 proof boundary

The module proves carrier sanity facts: bottom is below every element, every element is below top, e is distinct from top, and top is not below e. It also compiles the three distinguished-value equations for f_{k,n}. These are not a substitute for D2's bounded distributive lattice and Heyting-adjunction proofs, nor D3's general atom-count characterization.

## D2 — bounded distributive lattice and Heyting adjunction

`lean/ArtMatEngine/D2Laws.lean` contains kernel-checked proofs, for all natural n and all elements of A_n, of:

- Reflexivity, antisymmetry and transitivity of the order.
- Associativity, commutativity and idempotence of meet and join.
- Both absorption laws and both distributive laws.
- Bottom/top identities on both sides, together with the least/greatest bounds.
- `le_meet_iff` and `join_le_iff`, characterizing meet as greatest lower bound and join as least upper bound.
- `heyting_adjunction`: `le (meet x z) y ↔ le z (implication x y)`.

The Heyting proof splits the fresh top and powerset cases. On the nontrivial powerset case it reduces the equivalence to a Boolean coordinate identity. It handles the subset and non-subset branches directly; it does not use `Classical.choice`.

`D2Examples.lean` instantiates the main adjunction and lattice-bound results on A_3. The audit command `#print axioms ArtMatEngine.heyting_adjunction` reports only Lean's standard `propext` and `Quot.sound` dependencies. No `sorry`, `admit` or user-declared axioms are present in the Lean sources.

## Reproduction

From `lean/`, run `lake clean && lake build`. The library is marked as Lake's default target so this command compiles all Lean modules rather than an empty target set. Toolchain: `leanprover/lean4:v4.19.0`. The Lake manifest has no external packages; Mathlib is not used. After build, all eight library modules under `ArtMatEngine` have generated `.olean` files.


## D3 — atom-count characterization of the implicit operations

\`lean/ArtMatEngine/D3Laws.lean\` closes the atom-count proof obligation for the encoded finite model. The proofs are parameterized by arbitrary \`n\`, \`k\`, and characteristic functions; the paper's intended parameter range remains \`validParameters n k := 3 ≤ n ∧ 1 ≤ k ∧ k < n\`.

### Atom-count lemmas

- \`atomCount_le_size\`: every subset contains at most \`n\` atoms.
- \`atomCount_eq_zero_iff\`: count zero iff the characteristic function is \`emptyBits\`.
- \`atomCount_eq_size_iff\`: count \`n\` iff the characteristic function is \`fullBits\`.

The latter two are proved by induction over \`Fin n\` and function extensionality, not by finite enumeration.

### Exact operation classification

- \`fKn_subset_eq_top_iff\`: for \`some bits\`, the result is TOP iff the atom count is at most \`k\` or equals \`n\` (the full-subset boundary).
- \`fKn_subset_eq_e_iff\`: for \`some bits\`, the result is \`e\` iff \`k < atomCount n bits\` and the count is strictly below \`n\`.
- \`fKn_eq_top_iff\`: the full-carrier statement additionally includes the fresh TOP input.
- \`fKn_eq_e_iff\`: the full-carrier statement requires a powerset input with count strictly between \`k\` and \`n\`.
- \`fKn_intermediate_characterization\`: under the source parameter guard and \`0 < count < n\`, the two output equivalences reduce exactly to \`count ≤ k\` versus \`k < count\`. Since the count is integral, the upper case is the paper's \`k+1\`-or-more branch.

These statements keep the three distinguished inputs distinct: bottom (empty subset), \`e\` (full subset), and fresh \`top\`. Existing simp theorems retain their separate values under \`fKn\`.

\`D3Examples.lean\` checks the generic statements at \`A_3\`, the \`k=1\` singleton/two-atom split, and all three distinguished boundary values. The proof is compiled by the default Lake target. The D3 build uses Lean's core only; no Mathlib or external Lake dependency is introduced.
