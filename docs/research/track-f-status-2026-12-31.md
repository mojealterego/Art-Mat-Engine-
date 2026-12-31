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

F2 now has a STATIC-DRAFT core in `lean/ArtMatEngine/GeneralPP.lean`:
finite conjunctions of atomic predicates with existential assignments are
preserved by a map that preserves every indexed atom. It is not marked PASS
because Lean compilation is unavailable here. The full finitary-signature
syntax, free-variable handling and equality closure remain to be added and
proved.

F3–F5 remain open: general implicit-operation extension, faithful
term equivalence/Beth-companion formalization, and the general amalgamation /
CEP / no-simple-Beth-companion chain.
