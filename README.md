# Art-Mat-Engine

A research-grade mathematical engine for finite algebra, implicit operations and formal verification. The initial research implementation follows *An Addendum to “The Theory of Implicit Operations”* by Carai, Kurtzhals and Moraschini (arXiv:2601.00006v2, 2026).

## Implemented

- Finite Heyting algebras A_n with a fresh top distinct from the full powerset element e.
- Heyting implication, negation, atom extraction and atom-permutation automorphisms, with seeded generated tests and an independent bitmask/truth-table oracle.
- Exhaustive finite congruence enumeration with a Bell-number preflight guard, validated quotient construction and projection-homomorphism checks.
- Public validators for total homomorphisms, injective embeddings and bijective automorphisms, including nullary constants and complete-signature checks.
- Finite interpretation of the implicit operations f(k,n).
- The Section 2 eight-element counterexample, including its operation tables and pp-defined operation.
- Exhaustive subalgebra, congruence and homomorphic-image enumeration for the Section 2 finite algebra.
- Quotient construction with validated congruence kernels and explicit quotient projections.
- A finite certificate for the Section 2 quotient obstruction, including an explicit pp witness and the mismatch between the pp value and inherited operation value.
- Negative regressions distinguishing implicit definability from congruence preservation.
- Executable Section 3 pp-formula semantics, existential witness construction and Proposition 3.7 validation for A_3, A_4 and A_5.
- Concrete finite expansions B_n = A_n[L_{F_n}] with the exact Heyting signature and every total unary interpretation l_{f_{k,n}}.
- Finite congruence-preservation checks on every subalgebra of B_3 and B_4, with explicit congruence-extension witnesses into the full A_n reduct.
- Atom-permutation automorphisms of B_n, pointwise stabilizer automorphisms, conjugacy witnesses for pairs of embeddings, and finite amalgamation witnesses for subalgebra diagrams in B_3 and B_4, including the separate one-element trivial case.
- A C5 proof-obligation certificate for the no-simple-Beth-companion contradiction, with an explicit A_2 atom-generated subalgebra, the atom-swap naturality conflict, and a separate ledger of published theorem dependencies.

## Verification

Requirements: Python 3.11+; no runtime dependencies.

Run:

```bash
python -m pip install -e .
python -m ruff check src tests
python -m ruff format --check src tests
python -m compileall -q src tests
python3 scripts/amtest -v
python3 scripts/amtest --json build/test-report.json --junit-xml build/test-results.xml
```

The repository includes `scripts/amtest`, a dependency-free test runner built on
the standard-library `unittest` protocol. It provides recursive discovery,
stable test IDs, timings, fail-fast mode and JSON/JUnit reports, so the suite
does not depend on pytest being installed. The exhaustive finite algorithms are
intended for small carriers. C3 principal-filter congruence enumeration is
exhaustive, but its subalgebra search considers every non-empty subset of B_n's
carrier; the default 250,000-candidate guard therefore permits B_3 and B_4 and
rejects larger searches unless explicitly raised. General congruence,
amalgamation and Beth-companion theorems are not proved by these finite checks.
The older generic partition and isomorphism enumerators also grow with Bell
numbers and factorial carrier size.

F2 also includes `scripts/f2check`, an independent finite semantic kernel. It
checks the F2 source contract and exhaustively validates binary relation atoms,
equality atoms, short conjunctions, free-variable assignments and mapped
existential witnesses. Its result is `PASS-SIM`, not a claim that the pinned
Lean compiler was replaced.

`scripts/artmat-lean` provides the versioned **Art-Mat Lean 4.19.0 Compatible**
profile. It adds a deterministic driver, toolchain manifest, source SHA-256 and
machine-readable F2 proof receipt. This is the project's own F2-compatible
formal profile, not a claim of implementing the entire Lean language.

The quotient-obstruction certificate and independent finite witness checks validate the concrete algebraic counterexample. The general preservation principle for existential-positive formulas is used as the mathematical inference in the paper, not claimed as an independently machine-proved theorem. The complete repository suite currently contains 71 tests. Track A5 compares 120 seeded generated A_n models against an independent bitmask oracle (1,680 operation pairs and 1,200 Heyting-adjunction triples) and exhaustively checks all ordered implication pairs for n=1..4. Track A6 cross-checks congruence sets against an independent restricted-growth-string partition generator and pairwise compatibility oracle, then validates every quotient projection against all operation tables. Track A7 exposes reusable public homomorphism, embedding and automorphism validators used by the C4 witness constructors. C5's executable contradiction is conditional on published general results from the addendum and the base paper; the Python certificate checks the finite witnesses and proof-dependency chain, not those external theorems themselves. The exact final commit and verification commands are recorded in ROADMAP.md.

## Mathematical convention

For A_n, the special element TOP is strictly greater than every subset, including the full set e. Thus e < TOP; confusing these elements breaks the construction and the operation definitions.

## Lean 4 formalization

A dependency-free Lean 4 project now lives in `lean/`. It pins `leanprover/lean4:v4.19.0` and defines the carrier A_n, its order, meet, join, Heyting implication, negation, and the finite family f_{k,n}. D2 proves the bounded distributive lattice laws and Heyting adjunction for every n. Reproduce the full library build with `cd lean && lake clean && lake build`. The proof scope and remaining D4–D5 obligations are documented in `docs/research/lean-formalization.md`.

## Research source

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, *An Addendum to “The Theory of Implicit Operations”*, arXiv:2601.00006v2 (21 June 2026). See `docs/research/implicit-operations-addendum.md`.

## Status

The finite Section 2 enumerator and quotient-obstruction certificate are implemented; B4 and B5 are closed. The concrete B_n and L_{F_n} implementation is complete; C2 is closed. C3 verifies finite congruence preservation and extension witnesses for B_3 and B_4. C4 implements finite automorphism, embedding-conjugacy and nontrivial amalgamation witnesses for B_3 and B_4. C5 records the no-simple-Beth-companion contradiction with explicit literature dependencies; the cited arbitrary-class theorems are not independently proved in Python. D1–D4 now have a pinned, dependency-free Lean 4 project. D2 proves the bounded distributive lattice laws and Heyting adjunction; D3 proves the exact atom-count characterization of f(k,n); D4 formally ports the Section 2 finite counterexample and quotient obstruction, plus the feasible A2/naturality fragment of Section 3. General arbitrary-class Beth-companion and variety-theoretic conclusions remain literature dependencies. D5 is closed: the pinned Lean proof suite now runs with networking disabled through scripts/verify-lean-offline.sh.

Track E is closed. The provenance registry and coverage report make the source version, theorem locators, checked finite facts, logical inferences and intentionally unproved literature results machine-auditable.

Track F has begun. F1 has a source-independent Lean draft over arbitrary types, but remains STATIC-DRAFT until compiled with the pinned Lean toolchain; F2–F5 remain open until the general pp, implicit-operation, Beth-companion and amalgamation theorems are formalized with their hypotheses and proofs.
