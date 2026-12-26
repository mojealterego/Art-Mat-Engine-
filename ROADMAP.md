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
- [ ] B4. Reproduce the quotient obstruction showing the pp expansion is not closed under H.
- [ ] B5. Add negative regression tests against assuming implicit definability implies congruence preservation.

## Track C — Section 3 Beth-companion results

- [ ] C1. Encode pp formulas phi(k,n) and validate the paper's characterization on A_n.
- [ ] C2. Represent expanded algebras B_n and language extension L_Fn.
- [ ] C3. Implement finite congruence-preservation and extension-witness checks.
- [ ] C4. Implement finite embedding/amalgamation witnesses and automorphism arguments.
- [ ] C5. Formalize the no-simple-Beth-companion argument without conflating finite evidence with the general proof.

## Track D — formal verification

- [ ] D1. Create a Lean 4 project with definitions of A_n, Heyting operations and f(k,n).
- [ ] D2. Prove bounded distributive lattice laws and Heyting adjunction.
- [ ] D3. Prove the atom-count characterization of f(k,n) for the finite model.
- [ ] D4. Port the Section 2 counterexample and Section 3 metatheorems where feasible.
- [ ] D5. Pin compiler/toolchain versions and run proofs offline.

## Acceptance gates

A checkbox is complete only when implementation exists, tests/proofs execute successfully, and reproducible commands and evidence are committed. Finite exhaustive checks are not substitutes for general mathematical proofs.
