# Research integration: implicit operations addendum

## Source identity

Luca Carai, Miriam Kurtzhals, Tommaso Moraschini, "An Addendum to The Theory of Implicit Operations", arXiv:2601.00006v2, 21 June 2026, 23 pages. Source supplied in this conversation: 2601.00006v2 (2).pdf.

The paper has two separate contributions. Both are tracked independently.

## Section 2 — pp expansion that is a proper quasivariety

The authors construct an expansion A of the eight-element chain Heyting algebra C8 with a constant and operations +, *, Box and Diamond. They prove that V(A) has a pp expansion that is a proper quasivariety, not a variety, and not congruence preserving.

The pp formula is phi(x,y) := exists z (x + y = Diamond(z)). It defines an extendable implicit unary operation. On A its value is a3 at 0 and a1 at every nonzero element.

Engineering consequence: implicit definability and extendability do not imply congruence preservation. Closure under subalgebras, products, homomorphic images, and congruence preservation must be tested separately.

## Section 3 — Beth companion without a simple Beth companion

For a finite atom set N with cardinality n, define A_n = P(N) union {1}, where the added 1 is a fresh top strictly above the full subset e=N. For powerset elements a,b, the Heyting implication is:

a -> b = 1 when a <= b;
a -> b = b when a = 1;
a -> (N minus a) union b otherwise.

For n >= 3 and 1 <= k <= n-1, the paper defines pp formulas phi(k,n) and proves they induce total extendable implicit operations f(k,n). Their interpretation on A_n is:

f(k,n)(a) = 1 if a is 0, e, or 1;
f(k,n)(a) = 1 if 0 < a < e and the number of atoms below a is at most k;
f(k,n)(a) = e if 0 < a < e and the number of atoms below a is at least k+1.

The family F_n={f(k,n):1<=k<=n-1} expands A_n to B_n. The paper proves B(n)=V(B_n), that B(n) is an arithmetical variety with the congruence extension and amalgamation properties, and that it is a congruence-preserving Beth companion of V(A_n). For n>=3, V(A_n) has no simple Beth companion.

## Implemented finite-model slice

- src/artmat/heyting.py: finite carrier, order, meet, join, Heyting implication, negation, atom extraction, atom-permutation automorphisms, and exhaustive algebra-law validation.
- src/artmat/implicit_operations.py: finite interpretation of f(k,n), matching Corollary 3.8.
- tests/test_heyting.py: lattice/Heyting law checks, threshold tests, automorphism preservation, and invalid-input boundaries.

Critical invariant: the fresh top 1 is distinct from the full powerset element e. The carrier has 2^n+1 elements, not 2^n.

## Scope limitations

This executable finite model is not a machine proof of the paper's general metatheorems. It does not yet prove Beth definability, general amalgamation, or general closure results. A general pp-formula evaluator and Lean 4 proof layer are separate roadmap items.

## Terminology and soundness rules

Implicit operation, extendable implicit operation, pp expansion, Beth companion, simple Beth companion, congruence preserving, congruence extension property, amalgamation property, and strong epimorphism surjectivity are distinct concepts. Keep them distinct in APIs and proof obligations. Do not generalize a theorem beyond its hypotheses.

The paper cites Carai, Kurtzhals and Moraschini, The Theory of Implicit Operations, arXiv:2512.14326v3 (2025), as its foundational source. That base paper must also be ingested before claiming complete coverage of the theory.


## Executable Section 2 model

The second implementation slice now includes the eight-element chain expansion from Theorem 2.1. Module src/artmat/section2_counterexample.py encodes the complete operation tables +, *, Box and Diamond, Heyting-chain operations, the pp relation exists z (x+y=Diamond(z)), the subalgebra A minus {a4}, and the proposed congruence theta identifying a6 with 1. Its validators exhaustively check uniqueness/totality of the pp operation, closure of the subalgebra, and compatibility of theta with every operation. Tests are in tests/test_section2_counterexample.py.

This verifies the finite algebraic witnesses used in the paper's argument. The final model-theoretic proof that the quotient is excluded from the pp expansion remains a formal proof obligation, not a result inferred merely from these finite checks.
