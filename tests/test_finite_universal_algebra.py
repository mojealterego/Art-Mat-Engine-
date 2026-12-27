import unittest

from artmat.finite_universal_algebra import FiniteAlgebra, FiniteOperation
from artmat.section2_counterexample import (
    A1,
    A2,
    A3,
    A5,
    A6,
    ELEMENTS,
    ONE,
    SUBALGEBRA_WITHOUT_A4,
    ZERO,
    Section2Counterexample,
)


class FiniteUniversalAlgebraTests(unittest.TestCase):
    def setUp(self):
        self.model = Section2Counterexample()
        self.algebra = self.model.as_finite_algebra()

    def test_signature_is_total_and_includes_all_constants(self):
        self.assertEqual(len(self.algebra.carrier), 8)
        self.assertEqual(
            {operation.name for operation in self.algebra.operations},
            {
                "bottom",
                "top",
                "constant_a5",
                "meet",
                "join",
                "implication",
                "plus",
                "multiply",
                "box",
                "diamond",
            },
        )
        self.assertEqual(self.algebra.generated_subalgebra(()), SUBALGEBRA_WITHOUT_A4)

    def test_exact_subalgebra_enumeration(self):
        found = set(self.algebra.enumerate_subalgebras())
        self.assertEqual(found, {frozenset(ELEMENTS), SUBALGEBRA_WITHOUT_A4})

    def test_congruences_of_a_are_identity_and_universal(self):
        congruences = self.algebra.enumerate_congruences()
        identity = tuple(frozenset((value,)) for value in ELEMENTS)
        universal = (frozenset(ELEMENTS),)
        self.assertEqual(len(congruences), 2)
        self.assertEqual(
            {frozenset(congruence) for congruence in congruences},
            {frozenset(identity), frozenset(universal)},
        )

    def test_exact_three_congruences_on_proper_subalgebra(self):
        subalgebra = self.algebra.subalgebra(SUBALGEBRA_WITHOUT_A4)
        congruences = subalgebra.enumerate_congruences()
        identity = tuple(frozenset((value,)) for value in subalgebra.carrier)
        theta = tuple(
            frozenset(block)
            for block in (
                (ZERO,),
                (A1,),
                (A2,),
                (A3,),
                (A5,),
                (A6, ONE),
            )
        )
        universal = (SUBALGEBRA_WITHOUT_A4,)
        self.assertEqual(len(congruences), 3)
        self.assertEqual(
            {frozenset(congruence) for congruence in congruences},
            {frozenset(identity), frozenset(theta), frozenset(universal)},
        )
        self.assertTrue(subalgebra.is_congruence(theta))

    def test_quotient_by_theta_is_well_defined_and_projects_a6_to_one(self):
        subalgebra = self.algebra.subalgebra(SUBALGEBRA_WITHOUT_A4)
        theta = (
            frozenset((ZERO,)),
            frozenset((A1,)),
            frozenset((A2,)),
            frozenset((A3,)),
            frozenset((A5,)),
            frozenset((A6, ONE)),
        )
        quotient = subalgebra.quotient(theta)
        self.assertEqual(len(quotient.algebra.carrier), 6)
        self.assertEqual(quotient.project(A6), quotient.project(ONE))
        self.assertNotEqual(quotient.project(A5), quotient.project(A6))
        self.assertEqual(
            quotient.algebra.apply("plus", quotient.project(ZERO), quotient.project(ONE)),
            quotient.project(A6),
        )

    def test_homomorphic_images_up_to_isomorphism_match_the_claim(self):
        subalgebra_images = self.algebra.enumerate_homomorphic_images(SUBALGEBRA_WITHOUT_A4)
        self.assertEqual({len(image.algebra.carrier) for image in subalgebra_images}, {1, 6, 7})
        self.assertEqual(sum(len(image.kernels) for image in subalgebra_images), 3)

        algebra_images = self.algebra.enumerate_homomorphic_images()
        self.assertEqual({len(image.algebra.carrier) for image in algebra_images}, {1, 8})
        self.assertEqual(sum(len(image.kernels) for image in algebra_images), 2)

    def test_canonical_signature_is_invariant_under_renaming(self):
        left = FiniteAlgebra(
            (0, 1),
            (
                FiniteOperation("bottom", 0, lambda _args: 0),
                FiniteOperation("top", 0, lambda _args: 1),
                FiniteOperation("meet", 2, lambda args: min(args)),
            ),
        )
        right = FiniteAlgebra(
            ("zero", "unit"),
            (
                FiniteOperation("bottom", 0, lambda _args: "zero"),
                FiniteOperation("top", 0, lambda _args: "unit"),
                FiniteOperation(
                    "meet",
                    2,
                    lambda args: "zero" if "zero" in args else "unit",
                ),
            ),
        )
        self.assertEqual(left.canonical_signature(), right.canonical_signature())

    def test_invalid_operation_signatures_and_quotients_fail_closed(self):
        with self.assertRaises(ValueError):
            FiniteAlgebra((0, 1), (FiniteOperation("bad", 1, lambda _args: 2),))
        with self.assertRaises(ValueError):
            self.algebra.quotient((frozenset((ZERO, A1)),))
        with self.assertRaises(ValueError):
            self.algebra.apply("plus", ZERO)


if __name__ == "__main__":
    unittest.main()
