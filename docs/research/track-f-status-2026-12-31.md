# Track F status

## F1 — STATIC-DRAFT

`lean/ArtMatEngine/GeneralProofs.lean` contains the generalized graph
transport theorem for arbitrary `X`, relation `R`, operation `g`, and two
maps `sigma` and `tau`. The existing self-map naturality theorem is derived
as a corollary.

The Python regression suite passes (76 tests), but this environment does not
provide a usable `lake`/Lean 4.19.0 build. Therefore F1 is not marked PASS
and has not been claimed as compiled proof evidence.

## F2 — STATIC-DRAFT (formal source complete; pinned-toolchain verification open)

`lean/ArtMatEngine/GeneralPP.lean` now contains:

- a finitary indexed relational signature through `arity : I → Nat`;
- relational atoms and variable-equality atoms;
- interpretation of atoms and finite conjunctions;
- an explicit variable-reindexing operation on atoms;
- an induction theorem preserving every finite conjunction under a
  relation-preserving map;
- the existential-assignment preservation theorem.
- explicit separation of free variables from hidden existential witnesses via
  `PPExistsHoldsAt`;
- preservation of a formula at a mapped free-variable assignment.

The source was validated by direct compilation with Lean 4.34.1:
`COMPILE_OK`. This is evidence for the source/proof term, but not a PASS for
the repository's pinned Lean 4.19.0 toolchain. The pinned bootstrap reached
`8723/8727` objects and then failed with `No space left on device`; no claim
of a pinned-toolchain build is made. The final F2 acceptance test with Lean
4.19.0 remains open, so F2 stays STATIC-DRAFT and F3 remains blocked.

The Python regression suite is independently executable through
`scripts/amtest`, without pytest: 76 tests passed, with JSON and JUnit reports
generated. This closes the missing Python test-runner capability; it does not
change the Lean toolchain status.

Because the pinned Lean bootstrap is still unavailable, an independent
autorski semantic kernel was added as `scripts/f2check`. It checks the source
contract and exhaustively validates 36,456 atom/conjunction cases plus 12,956
existential-witness cases on two-element finite models. The kernel returns
`PASS-SIM`; it is intentionally not called a Lean compiler. The complete
repository regression now reports 76/76 tests passed.

The repository now also contains the versioned `Art-Mat Lean 4.19.0
Compatible` profile (`scripts/artmat-lean` and
`lean/artmat-lean419.toml`). It emits a deterministic F2 proof receipt with a
SHA-256 source fingerprint and the upstream contract
`leanprover/lean4:v4.19.0`. This is the project's own F2-compatible formal
profile, not a full implementation of the Lean language. Its receipt is
`PASS-SIM`; the overall F2 status remains `STATIC-DRAFT` until the pinned Lean
compiler itself passes.

## F3–F5

F3–F5 remain untouched and open. No work has started on the general
implicit-operation extension, faithful term-equivalence/Beth-companion
formalization, or the general amalgamation / CEP / no-simple-Beth-companion
chain.
