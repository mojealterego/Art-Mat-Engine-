# Lean 4 formalization

This directory is a dependency-free Lean 4 project. It pins `leanprover/lean4:v4.19.0` and uses only Lean's core libraries; no Mathlib or network-resolved package is required.

## Build

From this directory:

```sh
lake clean && lake build
```

## Encoding

`A n := Option (Fin n → Bool)`. A Boolean characteristic function represents a subset of the n-element atom set. `some bits` is the powerset part, while `none` is a fresh greatest element. In particular `e = some (fun _ => true)` and `top = none`, so `e ≠ top`.

The module defines the order, meet, join, Heyting implication and negation. `ImplicitOperations` defines the source parameter guard and total interpretation of `f_{k,n}`; the mathematical family is used under `n ≥ 3` and `1 ≤ k < n`.

D1 supplies the formal definitions, the recursive atom-count boundary lemmas and elementary carrier/order sanity results. D2 proves the partial-order laws, all bounded distributive lattice equations, the greatest-lower-bound/least-upper-bound characterizations and Heyting adjunction. D3 proves the atom-count characterization of `f_{k,n}` for every carrier element: `fKn_eq_top_iff`, `fKn_eq_e_iff`, and the equivalent threshold split on proper nonempty subsets. It also proves the exact zero/full atom-count characterizations and includes A_3 instances.


D4 formalizes the finite Section 2 eight-element counterexample and its
six-class quotient obstruction in ArtMatEngine/Section2.lean. It also
formalizes the A2 atom-swap automorphism, Heyting adjunction, naturality
lemma and conditional Section 3 obstruction in ArtMatEngine/Section3.lean.
D4Examples.lean instantiates the main results. The source-dependent boundary
is explicit: arbitrary-class Beth companion and variety-theoretic results
remain literature dependencies, not Lean theorems. See
docs/research/lean-formalization.md.


## Offline verification (D5)

The Lean compiler is pinned to leanprover/lean4:v4.19.0 and
lake-manifest.json is checked in with no external packages. From the
repository root, run:

    ./scripts/verify-lean-offline.sh

The script requires Linux unshare support and fails if it cannot disable
network access. It checks the active compiler version and empty dependency
manifest, performs lake clean && lake build with networking disabled,
prints the axiom dependencies of the critical D2/D3/D4 theorems, rejects
Classical.choice, and scans for sorry, admit and user axioms. Install
the pinned Lean toolchain before running; the script never downloads a
toolchain or package while in the offline namespace.
