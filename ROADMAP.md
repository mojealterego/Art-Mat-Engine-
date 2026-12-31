# Roadmap

## Track A — finite algebra kernel

- [x] A1. Model finite Heyting algebras A_n with a fresh top distinct from e.
- [x] A2. Implement lattice operations, Heyting implication and negation.
- [x] A3. Implement finite interpretation of f(k,n).
- [x] A4. Add exhaustive algebra-law and boundary tests for small n.
- [x] A5. Add property-based generation and an independent truth-table oracle.
- [x] A6. Add finite congruence enumeration and quotient construction.
- [x] A7. Add homomorphism, embedding and automorphism validators.

## Track B — Section 2 counterexample

- [x] B1. Encode C8, expanded algebra A, and operation tables +, *, Box, Diamond.
- [x] B2. Enumerate subalgebras, congruences and homomorphic images.
- [x] B3. Encode phi(x,y) := exists z (x+y=Diamond(z)) and verify unique outputs on A.
- [x] B4. Reproduce the quotient obstruction showing the pp expansion is not closed under H.
- [x] B5. Add negative regression tests against assuming implicit definability implies congruence preservation.

## Track C — Section 3 Beth-companion results

- [x] C1. Encode pp formulas phi(k,n) and validate the paper's characterization on A_n.
- [x] C2. Represent expanded algebras B_n and language extension L_Fn.
- [x] C3. Implement finite congruence-preservation and extension-witness checks.
- [x] C4. Implement finite embedding/amalgamation witnesses and automorphism arguments.
- [x] C5. Formalize the no-simple-Beth-companion argument without conflating finite evidence with the general proof.

## Track D — formal verification

- [x] D1. Create a Lean 4 project with definitions of A_n, Heyting operations and f(k,n).
- [x] D2. Prove bounded distributive lattice laws and Heyting adjunction.
- [x] D3. Prove the atom-count characterization of f(k,n) for the finite model.
- [x] D4. Port the Section 2 counterexample and the feasible Section 3 metatheorems; general model-theoretic results remain explicit literature dependencies.
- [x] D5. Pin compiler/toolchain versions and run proofs offline with a checked-in dependency manifest and network-isolated verification script.

## Track E — proof provenance and literature boundary

- [x] E1. Create a machine-validated registry of every literature dependency used by the conditional C5 proof.
- [x] E2. Add source-version and locator evidence for each registry entry.
- [x] E3. Generate a reproducible proof-coverage report separating finite checks, logical inference and unproved published results.

## Track F — independent general-theorem formalization

- [ ] F1. Prove the source-independent graph-uniqueness/naturality rule for arbitrary types and two graph-transporting maps. (STATIC-DRAFT: Lean unavailable in this environment.)
- [ ] F2. Formalize preservation of existential-positive/pp formulas under homomorphisms for arbitrary finitary signatures. (STATIC-DRAFT core added; Lean compilation pending.)
- [ ] F3. Formalize the general implicit-operation preservation and extension lemmas needed by the Beth-companion argument.
- [ ] F4. Formalize the Beth-companion/faithful-term-equivalence theorem with all hypotheses explicit.
- [ ] F5. Formalize the general amalgamation, CEP and no-simple-Beth-companion conclusions and close the independent proof audit.

## Verification record — 27 December 2026

The full repository was checked out from GitHub commit `e061c7ec7590158f865664971fa1da121de7a0fd` in an isolated Python 3.11 execution environment. After repository-wide Ruff repairs, the exact checkout passed:

- `python -m pip install -e .` — PASS
- `python -m ruff check src tests` — PASS
- `python -m ruff format --check src tests` — PASS
- `python -m compileall -q src tests` — PASS
- `python -m unittest discover -s tests -v` — PASS, 46 tests

The final lint-clean source and tests are committed in the follow-up verification commit. This evidence closes the finite implementation gates B4, B5 and C2. It does not claim a machine proof of the paper's general model-theoretic results.



## Verification record — 27 December 2026 (C3)

C3 was implemented on the existing main branch from baseline commit f078481a91e48eb87b96f066a3633bfa7b5c8ca1. The repository was checked out from the exact candidate tree in an isolated Python 3.11 environment. Final checks on that complete tree:

- python -m pip install -e . — PASS
- python -m ruff check src tests — PASS
- python -m ruff format --check src tests — PASS
- python -m compileall -q src tests — PASS
- python -m unittest discover -s tests -v — PASS, 52 tests

C3 finite evidence:
- B_3: all 6 subalgebras, 29 local Heyting congruences, all 29 preserved by the expanded signature, and 29 explicit extensions to congruences of the full B_3.
- B_4: all 16 subalgebras, 111 local Heyting congruences, all 111 preserved, and 111 explicit extensions to the full B_4.
- The full reduct congruence sets have 9 members for A_3 and 17 for A_4; all are compatible with the expanded B_n signature.
- For every B_3 subalgebra, the principal-filter enumeration was cross-checked against exhaustive partition enumeration.
- B_5 is rejected by the default exhaustive candidate-subset guard before subalgebra enumeration: 8,589,934,591 candidate subsets exceed the 250,000 default limit.

This closes the finite implementation gate C3. It does not machine-prove the arbitrary-n results or the class-level Beth-companion, CEP, AP, and strong-epimorphism arguments in the paper. C4 and C5 remain open.

## Verification record — 27 December 2026 (C4)

C4 was implemented on the existing main branch from baseline commit 17b6304fb2855619f12cd579820b471c82facf9b. The exact complete repository tree was tested in an isolated Python 3.11 environment.

Final commands on the C4 candidate tree:
- python -m pip install -e . — PASS
- python -m ruff check src tests — PASS
- python -m ruff format --check src tests — PASS
- python -m compileall -q src tests — PASS
- python -m unittest discover -s tests -v — PASS, 58 tests

Finite C4 evidence:
- Proposition 3.12: every atom permutation was tested as an automorphism of the complete expanded signature; 6 permutations for B_3 and 24 for B_4.
- Proposition 3.13(i): a pointwise-stabilizing atom transposition was constructed for every eligible pair (C,b), with b outside C and b != e; 24 witnesses for B_3 and 160 for B_4.
- Proposition 3.13(ii): three ordered pairs of embeddings were checked for every subalgebra; 18 conjugacy diagrams for B_3 and 48 for B_4.
- Proposition 3.20, finite nontrivial branch: every ordered pair of concrete subalgebras was used to form an intersection-source diagram and a commuting amalgam into B_n; 36 diagrams for B_3 and 256 for B_4.
- Proposition 3.20, trivial branch: a separate constructor validates three one-element algebras with the complete L_{F_n} signature and builds their unique commuting one-element amalgam.

The nontrivial constructor accepts concrete subalgebras of B_n and embeddings into those subalgebras. The trivial branch is represented separately by one-element finite algebras with the full signature. These finite witnesses do not machine-prove the arbitrary-n propositions or the class-level amalgamation property of B(n). C5 remains open.

## Verification record — 27 December 2026 (C5)

C5 was implemented on the existing main branch from baseline commit 88c95c69fbfacbda296b7cd66ccd3a721120c12a. The complete candidate repository was tested in an isolated Python 3.11 environment.

Final commands on the C5 candidate tree:
- python -m pip install -e . — PASS
- python -m ruff check src tests — PASS
- python -m ruff format --check src tests — PASS
- python -m compileall -q src tests — PASS
- python -m unittest discover -s tests -v — PASS, 65 tests

C5 finite checks:
- For n = 3, 4, 5 and 6, the full expanded subalgebra generated by one atom is exactly {0,a,not-a,e,1}.
- Its Heyting reduct is explicitly isomorphic to A_2; the two isomorphism maps are checked as inverses and preserve meet, join, implication and the bounds.
- The A_2 atom swap is transported to the five-element reduct and checked as an automorphism.
- The existing f_{1,n} interpretation is checked to take a to 1 and not-a to e, with e != 1.
- The naturality equation for a homomorphism-preserved implicit operation therefore forces g(not-a)=1 while the faithful-term-translation equation requires g(not-a)=e. The certificate detects and validates the contradiction.
- The proof trace has eight ordered steps and validates all six declared literature dependencies. It rejects missing dependencies, reordered proof steps, a constant translated term and a corrupted naturality value.

Published dependencies explicitly recorded:
- Addendum Claim 3.21, Corollary 3.8 and Theorem 3.9.
- Base paper Theorem 11.7, Proposition 10.22(ii) and Definition 3.5(i).

This closes C5's requested formalization of the contradiction with a strict boundary between finite checked facts, literature dependencies and logical inference. It is not a Lean proof and does not independently prove the cited general results. Track D remains open for formal verification.

## Acceptance gates

A checkbox is complete only when implementation exists, tests/proofs execute successfully, and reproducible commands and evidence are committed. Finite exhaustive checks are not substitutes for general mathematical proofs.


## Verification record — 27 December 2026 (D1)

D1 was implemented against the existing `main` baseline `e9723f47b64922b5e459fe71c72215d637e8a38c`. The `lean/` directory is a standalone Lake project pinned to `leanprover/lean4:v4.19.0` and has no external package dependencies.

The carrier is encoded as `Option (Fin n → Bool)`: `some bits` represents a subset of the atom set and `none` is the fresh greatest element. The full powerset element `e` remains `some (fun _ => true)`, so it is distinct from `top = none`. The Lean modules define the order, meet, join, Heyting implication, negation, atom counting, parameter guard and f_{k,n}. Compiled examples check atom counts and the operation on singleton/two-atom subsets of A_3, plus the 0/e/TOP boundary values.

Initial verification note: the first D1 `lake build` invocation was later found to have built no targets (`[0/0]`), so that earlier result did not establish module compilation. During D2 validation this was corrected: malformed line endings and top-level doc-comment delimiters in the D1 files were fixed, the missing atom-count boundary lemmas and non-decidable function-equality examples were repaired, and `lean_lib ArtMatEngine` was marked `@[default_target]`.

Corrected D1 verification, on the full tree that also contains D2:
- `cd lean && lake clean && lake build` — PASS; Lean compiled `FiniteHeyting`, `ImplicitOperations`, `D1Examples`, `D2Laws`, `D2Examples`, and the root `ArtMatEngine` module.
- Pinned compiler: Lean 4.19.0; no external Lake packages or Mathlib.

D1's definitions and boundary examples are now verified by actual compilation. The corrected D2 proof gate is recorded below. D3 (atom-count characterization) is closed. D4 (Section 2/3 port) is tracked in its verification record. D5 (offline/toolchain workflow hardening) remains open.


## Verification record — 27 December 2026 (D2)

D2 is implemented in `lean/ArtMatEngine/D2Laws.lean` and its concrete A_3 instantiations in `lean/ArtMatEngine/D2Examples.lean`. The library is the explicit Lake default target, so the clean default build compiles the complete imported library.

Kernel-checked results for arbitrary `n` and all `x y z : A n`:
- `le_refl`, `le_antisymm`, `le_trans`.
- Meet/join associativity, commutativity, idempotence and absorption.
- Both distributive laws.
- Bottom/top identities and lower/upper bound laws.
- `le_meet_iff` and `join_le_iff` (GLB/LUB characterizations).
- `heyting_adjunction`: `le (meet x z) y ↔ le z (implication x y)`.

Verification in the isolated pinned Lean 4.19.0 environment:
- `cd lean && lake clean && lake build` — PASS; all six `.olean` modules generated.
- A separate `#print axioms` audit reports `[propext, Quot.sound]` for the Heyting adjunction and lattice equation theorems; no `Classical.choice` dependency remains.
- Source scan — no `sorry`, `admit` or user-declared `axiom`.
- Lake manifest contains no external packages; no Mathlib dependency.

This closes D2 for the encoded A_n model. D3 remains open: the general atom-count characterization of `f_{k,n}` must be proved separately.


## Verification record — 27 December 2026 (A5–A7)

The remaining Track A acceptance gates were implemented and verified on the existing `main` branch from baseline `cb6a0620db566014e91b95313cdff4b3fbbfb46a`. Existing finite algorithms were retained where correct; the missing independent evidence, computational guard and public validator APIs were added.

### A5 — generated properties and independent truth-table oracle
- Added `tests/test_track_a_acceptance.py` with deterministic generation using `random.Random(0xA57A7)`; no third-party property-testing dependency is required.
- 120 generated A_n models with n in 1..6 and independently shuffled atom labels.
- 1,680 generated operand pairs compare order, meet, join and implication against an independent integer-bitmask model. Implication is computed by enumerating every candidate z and selecting the unique greatest element satisfying `x meet z <= y`; the oracle does not call production algebra methods.
- 1,200 generated triples independently check the Heyting adjunction.
- All ordered implication pairs are exhaustively checked for A_1 through A_4.

### A6 — congruences, quotients and resource guard
- Added exact `bell_number` preflight calculation and `max_partitions` to `FiniteAlgebra.enumerate_congruences` and `enumerate_homomorphic_images`. The default limit is 250,000 candidates; the caller must explicitly pass `None` to opt out. The guard executes before partition generation.
- Added independent restricted-growth-string partition generation and a pairwise operation-compatibility oracle in tests. Generated three finite algebras are compared against the production congruence enumerator.
- Every accepted congruence is used to construct a quotient; tests verify projection surjectivity and preservation of every operation, including nullary constants, across every carrier tuple.
- Invalid limits and over-limit searches fail closed before enumeration.

### A7 — public map validators
- Added and exported `validate_homomorphism`, `validate_embedding` and `validate_automorphism` in `artmat.finite_universal_algebra`.
- Each validator requires a total mapping with the exact source domain, matching operation-name/arity signatures, target-carrier images and preservation of every operation including constants. Embeddings additionally require injectivity; automorphisms additionally require surjectivity. Invalid arguments raise `TypeError` or `ValueError` with a diagnostic.
- Existing C4 automorphism/embedding constructors now delegate to these shared validators rather than duplicating the complete-signature checks.

### Verification
- `python -m ruff check src tests` — PASS.
- `python -m ruff format --check src tests` — PASS.
- `python -m compileall -q src tests` — PASS.
- `python -m unittest discover -s tests -v` — PASS, 71 tests.
- The six focused A5–A7 tests pass separately.

All Track A checkboxes A1–A7 are now closed. A5 uses deterministic property-based generation so runs are reproducible and remain offline; it is not presented as a statistical proof for arbitrary carriers. A6 and C3 retain explicit exponential-search limits.


## Verification record — 27 December 2026 (D3)

D3 was implemented on the existing \`main\` baseline \`2ac58a26f11a3df3785546dd39c1f5ce6cb366a9\`. The proof is in \`lean/ArtMatEngine/D3Laws.lean\`; concrete A_3 instances are in \`D3Examples.lean\`.

Kernel-checked results, for arbitrary natural \`n\` and \`k\` and every \`bits : Fin n → Bool\`:
- \`atomCount_le_size\`: the number of selected atoms is at most \`n\`.
- \`atomCount_eq_zero_iff\`: count zero iff the characteristic function is \`emptyBits\`.
- \`atomCount_eq_size_iff\`: count \`n\` iff the characteristic function is \`fullBits\`.
- \`fKn_subset_eq_top_iff\`: for a powerset input, TOP iff its atom count is at most \`k\` or equals \`n\`.
- \`fKn_subset_eq_e_iff\`: for a powerset input, \`e\` iff \`k < count < n\`.
- \`fKn_eq_top_iff\` and \`fKn_eq_e_iff\`: complete characterizations for every element of \`A n\`, including the fresh TOP input.
- \`fKn_intermediate_characterization\`: under the source guard \`validParameters n k\` and \`0 < count < n\`, the split is exactly \`count ≤ k\` versus \`k < count\` (equivalently at least \`k+1\`).

The full-carrier statements explicitly preserve the distinction between the empty subset, the full subset \`e\`, and the fresh greatest element \`top\`. The empty/full boundary equivalences are proved by induction over \`Fin n\`, not by finite carrier enumeration.

Verification on the exact candidate tree:
- \`cd lean && lake clean && lake build\` — PASS; the default target compiled the complete library, including \`D3Laws\` and \`D3Examples\`, with pinned Lean 4.19.0.
- \`#print axioms\` audit — PASS; no \`Classical.choice\` dependency in any D3 theorem. Dependencies are only Lean's standard \`propext\` and \`Quot.sound\` (the parameter-guarded intermediate theorem reports \`propext\` only).
- Lean source scan — PASS; no \`sorry\`, \`admit\` or user-declared \`axiom\`.
- \`python -m pip install -e . ruff\` — PASS.
- \`python -m ruff check src tests\` — PASS.
- \`python -m ruff format --check src tests\` — PASS (22 files).
- \`python -m compileall -q src tests\` — PASS.
- \`python -m unittest discover -s tests -v\` — PASS, 71 tests.

D3 closes the atom-count characterization for the repository's encoded finite \`A_n\` model. It does not claim a formalization of the addendum's class-level Beth-companion or other arbitrary-algebra metatheorems. D4 is closed by the verification record below; D5 remains open.



## Verification record — 29 December 2026 (D4)

D4 was implemented on the existing main branch from baseline
1c9169aa1f99eeee66c684180868c2d3188bde59. No branch was created.

### Section 2 — finite counterexample and quotient obstruction

- Added lean/ArtMatEngine/Section2.lean with the explicit eight-element
  expanded chain and the exact operation tables for meet, join, implication,
  plus, multiply, Box and Diamond.
- Proved that the pp relation exists z, x + y = Diamond z defines one value
  at every input: a3 at zero and a1 at every nonzero element.
- Proved closure of C=A\{a4} under the complete expanded signature.
- Proved theta equivalence, congruence compatibility for every operation
  restricted to C, and the explicit failure on A after adjoining a4.
- Added the six-class quotient with a canonical representative selector;
  proved projection compatibility for all operations on C.
- Proved totality and uniqueness of the same pp formula on the quotient.
  At [0], the pp value is [1]=[a6] while the inherited unary operation
  returns [a3], and those quotient classes are distinct.

### Section 3 — formalizable naturality fragment

- Added lean/ArtMatEngine/Section3.lean with the five-element A2 algebra,
  its order decision procedure, meet, join and Heyting implication.
- Proved Heyting adjunction for all 125 triples.
- Proved the atom-swap map is involutive and preserves the Heyting
  operations and distinguished constants.
- Proved the general lemma that a uniquely defined operation whose graph
  is preserved by a map commutes with that map.
- Proved the conditional A2 contradiction from the Corollary 3.8 values
  g(a)=TOP and g(not-a)=e.

The arbitrary-class claims about B(n), CEP/AP, congruence-preserving Beth
companions and absence of simple Beth companions are not asserted as
Lean-proved. Their general hypotheses remain explicit literature
dependencies in docs/research/lean-formalization.md and
docs/research/implicit-operations-addendum.md.

### Verification

- Pinned Lean 4.19.0; lake clean && lake build — PASS. The default target
  compiled all 11 project modules, including Section2, Section3,
  D4Examples and the root import.
- #print axioms audit — PASS. Section 2 finite theorems and Section 3
  finite algebra theorems depend only on Lean standard propext;
  uniquely_defined_operation_commutes and the conditional no-pp theorem
  report no axiom dependencies. No Classical.choice dependency was found.
- Lean source scan — PASS; no sorry, admit or user-declared axiom.
- python -m ruff check src tests — PASS.
- python -m ruff format --check src tests — PASS (22 files).
- python -m compileall -q src tests — PASS.
- python -m unittest discover -s tests -v — PASS, 71 tests.
- git diff --check — PASS.

D4 closes the finite Section 2 port and the explicitly bounded Section 3
naturality/A2 slice. It does not close D5, and it does not claim a formal
proof of the cited arbitrary-class metatheorems.


## Verification record — 29 December 2026 (D5)

- Lean is pinned by lean/lean-toolchain to leanprover/lean4:v4.19.0.
- Added lean/lake-manifest.json as a checked-in Lake lock/manifest with
  an empty package list. The project has no Mathlib or external Lake package.
- Added scripts/verify-lean-offline.sh. It enters a Linux network namespace
  with networking disabled, checks the exact active Lean version and
  manifest, runs lake clean && lake build, audits critical theorem
  dependencies with #print axioms, rejects Classical.choice, and scans
  Lean sources for sorry, admit and user-declared axioms.
- Verified lake clean && lake build inside unshare -n; all project Lean
  modules compiled successfully without network access.
- Verified the D2/D3/D4 axiom audit inside the same network-isolated
  namespace. Lean standard propext and Quot.sound are reported for the
  existing lattice/carrier theorems; D4 finite-model theorems report
  propext only. The naturality and conditional obstruction theorems
  report no axiom dependencies. No Classical.choice was found.
- The script deliberately fails closed if network namespace isolation is
  unavailable. It does not silently downgrade an offline proof run to an
  online build.

D5 closes the compiler pinning and offline proof-runner requirement. The
offline guarantee applies to the Lean formal verification workflow; Python
development tooling is not part of this D5 gate.
