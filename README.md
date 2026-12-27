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

## Verification

Requirements: Python 3.11+; no runtime dependencies.

Run:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

The exhaustive finite algorithms are intended for small carriers. Congruence enumeration grows with the Bell numbers, while exact isomorphism canonicalization is factorial in carrier size.

The quotient-obstruction certificate and independent finite witness checks validate the concrete algebraic counterexample. The general preservation principle for existential-positive formulas is used as the mathematical inference in the paper, not claimed as an independently machine-proved theorem. The complete repository test suite was executed on an isolated checkout derived from commit e061c7ec7590158f865664971fa1da121de7a0fd on 27 December 2026: all 46 tests passed. Ruff lint, Ruff formatting, and compileall also passed.

## Mathematical convention

For A_n, the special element TOP is strictly greater than every subset, including the full set e. Thus e < TOP; confusing these elements breaks the construction and the operation definitions.

## Research source

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, *An Addendum to “The Theory of Implicit Operations”*, arXiv:2601.00006v2 (21 June 2026). See `docs/research/implicit-operations-addendum.md`.

## Status

The finite Section 2 enumerator, quotient-obstruction certificate and negative regression tests passed the full 46-test repository suite; B4 and B5 are closed. The concrete B_n and L_{F_n} implementation is complete and passed the full suite; C2 is closed. General Beth-companion metatheorems and Lean 4 proofs remain separate roadmap work.
