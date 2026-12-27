# Track A finite algebra kernel — A5–A7

## A5: generated properties and independent truth-table oracle

`tests/test_track_a_acceptance.py` generates 120 deterministic A_n instances with n between 1 and 6, unique shuffled atom labels, and samples of powerset elements plus the fresh TOP. A test-only bitmask representation independently computes subset order, intersection, union and the greatest admissible Heyting implication. The implication oracle enumerates every possible z and selects the unique greatest one satisfying `x ∧ z ≤ y`; it does not call `FiniteHeytingAlgebra` operations.

The reproducible suite compares 1,680 generated pairs and checks 1,200 generated Heyting-adjunction triples. It also checks every ordered implication pair on A_1 through A_4. The generator is deterministic (`random.Random(0xA57A7)`) and uses only the Python standard library, so it remains offline and reproducible.

## A6: finite congruences and quotients

`FiniteAlgebra.enumerate_congruences` continues to enumerate partitions and validates compatibility for every operation and argument tuple. Before beginning, it calculates the exact Bell number B_n and compares it with `max_partitions` (default 250,000). `enumerate_homomorphic_images` forwards the same guard. Passing `None` explicitly opts out; invalid limits and over-limit requests fail closed.

The A6 tests use a second partition implementation based on restricted-growth strings and a pairwise compatibility oracle. For each of three finite algebras, they compare the complete congruence set. Each resulting quotient is then checked against its projection: the projection is onto the quotient carrier and preserves every operation, including constants, over all source argument tuples.

## A7: finite map validators

`artmat.finite_universal_algebra` exports three validators:

- `validate_homomorphism(source, target, mapping)` checks exact domain coverage, equal signatures, target membership and preservation of every operation, including nullary operations.
- `validate_embedding(...)` adds injectivity.
- `validate_automorphism(algebra, mapping)` validates an embedding from the algebra to itself and surjectivity onto the full carrier.

Successful validation returns `True`. Malformed API arguments raise `TypeError`; structurally invalid maps raise `ValueError`. The C4 automorphism and embedding constructors now call these same validators, ensuring the public validation and witness paths share one implementation.

## Reproduction

```sh
python -m pip install -e .
python -m ruff check src tests
python -m ruff format --check src tests
python -m compileall -q src tests
python -m unittest discover -s tests -v
```

The complete repository suite contains 71 tests. The A5–A7 acceptance module contains six focused tests. Exhaustive algorithms remain intended for small finite structures; A6's Bell-number guard prevents accidental unbounded partition enumeration.
