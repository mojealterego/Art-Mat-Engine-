# Art-Mat-Engine

A research-grade mathematical engine. The initial implementation formalizes finite Heyting algebras and the implicit operations introduced in *An Addendum to “The Theory of Implicit Operations”* (Carai, Kurtzhals, Moraschini, arXiv:2601.00006v2, 2026).

## Scope of this increment

- Exact finite model of the Heyting algebras \(A_n = \mathcal P(\{0,\ldots,n-1\}) \cup \{1\}\), where the added top element is distinct from the full subset \(e=\{0,\ldots,n-1\}\).
- Heyting implication and negation.
- The Section 2 eight-element counterexample, including its pp-defined operation and congruence witness.\n- The total implicit operations \(f_{k,n}\), for \(n\ge 3\) and \(1\le k\le n-1\).
- Exhaustive finite-model tests for lattice laws, the Heyting adjunction, operation values, and atom-count boundaries.

This is an executable finite-model reference, not a claim that the paper's general metatheorems have been machine-proved.

## Requirements

- Python 3.11+
- No runtime dependencies

## Run

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Mathematical convention

The special element `TOP` is strictly greater than every subset, including the full set `e`. Thus `e < TOP`; confusing these elements breaks the construction and the operation definitions.

## Research source

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, *An Addendum to “The Theory of Implicit Operations”*, arXiv:2601.00006v2 (21 June 2026). See `docs/research/implicit-operations-addendum.md`.

## Status

The first verified implementation slice covers Section 3's finite Heyting-algebra family and its explicitly defined operations. The Section 2 counterexample, general pp-formula evaluator, Beth companions, congruence theory and proof-assistant formalization remain separate work items; see `ROADMAP.md`.
