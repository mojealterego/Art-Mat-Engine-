# Track F status

## F1 — STATIC-DRAFT

`lean/ArtMatEngine/GeneralProofs.lean` contains the generalized graph
transport theorem for arbitrary `X`, relation `R`, operation `g`, and two
maps `sigma` and `tau`. The existing self-map naturality theorem is derived
as a corollary.

The Python regression suite passes (74 tests), but this environment does not
provide a usable `lake`/Lean 4.19.0 build. Therefore F1 is not marked PASS
and has not been claimed as compiled proof evidence.

## F2 — STATIC-DRAFT (in progress)

`lean/ArtMatEngine/GeneralPP.lean` now contains:

- a finitary indexed relational signature through `arity : I → Nat`;
- relational atoms and variable-equality atoms;
- interpretation of atoms and finite conjunctions;
- an explicit variable-reindexing operation on atoms;
- an induction theorem preserving every finite conjunction under a
  relation-preserving map;
- the existential-assignment preservation theorem.

The source is committed on `main` in commit
`121b6b57996044b53cf914adca49ba4456fcdd08`. It remains STATIC-DRAFT:
the local Lean bootstrap exhausted the 20 GB workspace during stage0
(`No space left on device`), so no Lean compilation result is claimed.
Free-variable/environment handling and the final F2 acceptance test remain
open.

## F3–F5

F3–F5 remain untouched and open. No work has started on the general
implicit-operation extension, faithful term-equivalence/Beth-companion
formalization, or the general amalgamation / CEP / no-simple-Beth-companion
chain.
