# Art-Mat-Engine

A research-grade mathematical engine for finite algebra, implicit operations and formal verification. The initial research implementation follows *An Addendum to “The Theory of Implicit Operations”* by Carai, Kurtzhals and Moraschini (arXiv:2601.00006v2, 2026).

## Implemented

- Finite Heyting algebras A_n with a fresh top distinct from the full powerset element e.
- Heyting implication, negation, atom extraction and atom-permutation automorphisms.
- Finite interpretation of the implicit operations f(k,n).
- The Section 2 eight-element counterexample, including its operation tables and pp-defined operation.
- Exhaustive subalgebra, congruence and homomorphic-image enumeration for the Section 2 finite algebra.
- Quotient construction with validated congruence kernels and explicit quotient projections.

## Verification

Requirements: Python 3.11+; no runtime dependencies.

Run:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

The exhaustive finite algorithms are intended for small carriers. Congruence enumeration grows with the Bell numbers, while exact isomorphism canonicalization is factorial in carrier size.

## Mathematical convention

For A_n, the special element TOP is strictly greater than every subset, including the full set e. Thus e < TOP; confusing these elements breaks the construction and the operation definitions.

## Research source

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, *An Addendum to “The Theory of Implicit Operations”*, arXiv:2601.00006v2 (21 June 2026). See `docs/research/implicit-operations-addendum.md`.

## Status

The finite Section 2 slice now includes exhaustive finite enumerations. It does not by itself prove the paper's general metatheorems or the model-theoretic quotient obstruction; those remain separate roadmap obligations.
