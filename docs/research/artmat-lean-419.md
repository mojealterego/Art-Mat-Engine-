# Art-Mat Lean 4.19.0 Compatible

The repository now contains an independent, self-maintained F2 profile named
`Art-Mat Lean 4.19.0 Compatible`.

It provides a deterministic driver (`scripts/artmat-lean`), a versioned
manifest (`lean/artmat-lean419.toml`), source-contract validation, SHA-256
source provenance and a finite semantic kernel for the F2 primitive-positive
fragment. The driver emits a proof receipt with status `PASS-SIM`.

The profile covers the implemented F2 scope: relational atoms, equality atoms,
finite conjunctions, free-variable assignments and mapped existential
witnesses. It is intentionally not described as a complete replacement for
the Lean language or compiler. The pinned upstream contract remains recorded
as `leanprover/lean4:v4.19.0`; therefore F2 remains `STATIC-DRAFT` until the
actual pinned Lean compiler build also passes.

```bash
python3 scripts/artmat-lean --receipt build/artmat-lean419-f2-receipt.json
```
