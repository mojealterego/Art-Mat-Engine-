# Roadmap

## Track A — finite algebra kernel

- [x] A1. Model finite Heyting algebras A_n with a fresh top distinct from e.
- [x] A2. Implement lattice operations, Heyting implication and negation.
- [x] A3. Implement finite interpretation of f(k,n).
- [x] A4. Add exhaustive algebra-law and boundary tests for small n.
- [ ] A5. Add property-based generation and an independent truth-table oracle.
- [ ] A6. Add finite congruence enumeration and quotient construction.
- [ ] A7. Add homomorphism, embedding and automorphism validators.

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
- [ ] D2. Prove bounded distributive lattice laws and Heyting adjunction.
- [ ] D3. Prove the atom-count characterization of f(k,n) for the finite model.
- [ ] D4. Port the Section 2 counterexample and Section 3 metatheorems where feasible.
- [ ] D5. Pin compiler/toolchain versions and run proofs offline.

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

Exact verification in the isolated Lean 4.19.0 environment:
- `cd lean && lake build` — PASS.
- Build completed successfully with the pinned compiler; no Mathlib or external Lake dependency was resolved.

D1 closes only the formal project and definition gate. The bounded distributive lattice and Heyting-adjunction proofs (D2), atom-count characterization (D3), Section 2/3 port (D4), and offline/toolchain proof workflow (D5) remain open. No D2/D3 theorem is claimed by this build.
