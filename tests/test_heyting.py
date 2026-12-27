import unittest
from itertools import permutations

from artmat import TOP, FiniteHeytingAlgebra, implicit_operation_f_kn


class FiniteHeytingAlgebraTests(unittest.TestCase):
    def test_carrier_has_powerset_plus_fresh_top(self):
        algebra = FiniteHeytingAlgebra((0, 1, 2))
        self.assertEqual(len(algebra.elements), 9)
        self.assertNotEqual(algebra.e, TOP)
        self.assertTrue(algebra.leq(algebra.e, TOP))
        self.assertFalse(algebra.leq(TOP, algebra.e))

    def test_exhaustive_heyting_laws(self):
        for atoms in ((0, 1, 2), (0, 1, 2, 3)):
            with self.subTest(atoms=atoms):
                FiniteHeytingAlgebra(atoms).validate_heyting_laws()

    def test_implication_boundaries(self):
        algebra = FiniteHeytingAlgebra((0, 1, 2))
        a = frozenset({0})
        self.assertEqual(algebra.implication(TOP, a), a)
        self.assertEqual(algebra.implication(a, TOP), TOP)
        self.assertEqual(algebra.implication(a, a), TOP)
        self.assertEqual(algebra.negate(algebra.e), frozenset())

    def test_implicit_operation_threshold(self):
        algebra = FiniteHeytingAlgebra((0, 1, 2, 3))
        self.assertIs(implicit_operation_f_kn(algebra, 2, TOP), TOP)
        self.assertIs(implicit_operation_f_kn(algebra, 2, frozenset()), TOP)
        self.assertIs(implicit_operation_f_kn(algebra, 2, algebra.e), TOP)
        self.assertIs(implicit_operation_f_kn(algebra, 2, frozenset({0, 1})), TOP)
        self.assertEqual(implicit_operation_f_kn(algebra, 2, frozenset({0, 1, 2})), algebra.e)

    def test_every_valid_k_on_a3(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        for k in (1, 2):
            for value in algebra.elements:
                result = implicit_operation_f_kn(algebra, k, value)
                if value is not TOP and value != frozenset() and value != algebra.e:
                    self.assertEqual(result, TOP if len(value) <= k else algebra.e)

    def test_atom_permutations_preserve_operations(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        for ordering in permutations(algebra.atoms):
            auto = algebra.automorphism(dict(zip(algebra.atoms, ordering)))
            for x in algebra.elements:
                for y in algebra.elements:
                    self.assertEqual(auto[algebra.meet(x, y)], algebra.meet(auto[x], auto[y]))
                    self.assertEqual(auto[algebra.join(x, y)], algebra.join(auto[x], auto[y]))
                    self.assertEqual(
                        auto[algebra.implication(x, y)], algebra.implication(auto[x], auto[y])
                    )

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            FiniteHeytingAlgebra(())
        with self.assertRaises(ValueError):
            FiniteHeytingAlgebra((1, 1))
        algebra = FiniteHeytingAlgebra((0, 1, 2))
        with self.assertRaises(ValueError):
            implicit_operation_f_kn(algebra, 0, frozenset())
        with self.assertRaises(ValueError):
            implicit_operation_f_kn(algebra, 1, frozenset({9}))


if __name__ == "__main__":
    unittest.main()
