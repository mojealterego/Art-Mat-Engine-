# Art-Mat-Engine

A research-grade mathematical engine for finite algebra, implicit operations and formal verification. The initial research implementation follows *An Addendum to “The Theory of Implicit Operations”* by Carai, Kurtzhals and Moraschini (arXiv:2601.00006v2, 2026).

## Implemented

- Finite Heyting algebras A_n with a fresh top distinct from the full powerset element e.
- Heyting implication, negation, atom extraction and atom-permutation automorphisms.
- Finite interpretation of the implicit operations f(k,n).
- The Section 2 eight-element counterexample, including its operation tables and pp-defined operation.
- Exhaustive subalgebra, congruence and homomorphic-image enumeration for the Section 2 finite algebra.
- Quotient construction with validated congruence kernels and explicit quotient projections.
- A finite certificate for the Section 2 quotient obstruction, including an explicit pp witness and the mismatch between the pp value and inherited operation value.
- Negative regressions distinguishing implicit definability from congruence preservation.
- Executable Section 3 pp-formula semantics, existential witness construction and Proposition 3.7 validation for A_3, A_4 and A_5.
- Concrete finite expansions B_n = A_n[L_{F_n}] with the exact Heyting signature and every total unary interpretation l_{f_{k,n}}.
- Finite congruence-preservation checks on every subalgebra of B_3 and B_4, with explicit congruence-extension witnesses into the full A_n reduct.

## Verification

Requirements: Python 3.11+; no runtime dependencies.

Run:

```bash
python -m pip install -e .
python -m ruff check src tests
python -m ruff format --check src tests
python -m compileall -q src tests
python -m unittest discover -s tests -v
```

The exhaustive finite algorithms are intended for small carriers. C3 principal-filter congruence enumeration is exhaustive, but its subalgebra search considers every non-empty subset of B_n's carrier; the default 250,000-candidate guard therefore permits B_3 and B_4 and rejects larger searches unless explicitly raised. General congruence, amalgamation and Beth-companion theorems are not proved by these finite checks. The older generic partition and isomorphism enumerators also grow with Bell numbers and factorial carrier size.

The quotient-obstruction certificate and independent finite witness checks validate the concrete algebraic counterexample. The general preservation principle for existential-positive formulas is used as the mathematical inference in the paper, not claimed as an independently machine-proved theorem. The complete repository test suite previously passed 46/46 on commit e061c7ec7590158f865664971fa1da121de7a0fd. C3 adds six regression tests for finite congruence preservation and extension witnesses; final verification for the resulting 52-test tree is recorded in ROADMAP.md.

## Mathematical convention

For A_n, the special element TOP is strictly greater than every subset, including the full set e. Thus e < TOP; confusing these elements breaks the construction and the operation definitions.

## Research source

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, *An Addendum to “The Theory of Implicit Operations”*, arXiv:2601.00006v2 (21 June 2026). See `docs/research/implicit-operations-addendum.md`.

## Status

The finite Section 2 enumerator, quotient-obstruction certificate and negative regression tests passed the full 46-test repository suite; B4 and B5 are closed. The concrete B_n and L_{F_n} implementation is complete; C2 is closed. C3 includes finite congruence-preservation and extension-witness checks for B_3 and B_4. General Beth-companion metatheorems and Lean 4 proofs remain separate roadmap work.
