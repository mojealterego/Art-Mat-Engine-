# Track F status

## F1 — STATIC-DRAFT

`lean/ArtMatEngine/GeneralProofs.lean` contains the generalized graph
transport theorem for arbitrary `X`, relation `R`, operation `g`, and two
maps `sigma` and `tau`. The existing self-map naturality theorem is derived
as a corollary.

The Python regression suite passes (74 tests), but this environment does not
provide `lake`/Lean 4.19.0. Therefore F1 is not marked PASS and has not been
claimed as compiled proof evidence.

## F2–F5

Still open: general pp preservation, implicit-operation extension, faithful
term equivalence/Beth-companion formalization, and the general amalgamation /
CEP / no-simple-Beth-companion chain.
