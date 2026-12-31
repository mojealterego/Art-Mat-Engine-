# Independent F2 semantic kernel

`scripts/f2check` is an autorski, dependency-free verifier for the finite
semantic contract represented by `lean/ArtMatEngine/GeneralPP.lean`.

It checks the source contract and exhaustively enumerates two-element domains,
all binary source/target relations, all functions between the domains, all
binary relational/equality atoms, short finite conjunctions, free-variable
assignments and mapped hidden existential witnesses.

The result is deliberately named `PASS-SIM`. It is independent evidence for
the F2 mathematics and does not pretend to be a Lean compiler or to validate
the pinned `leanprover/lean4:v4.19.0` toolchain. F2 therefore remains
`STATIC-DRAFT` until the pinned Lean build itself passes.

```bash
python3 scripts/f2check --json build/f2-semantic-report.json
```
