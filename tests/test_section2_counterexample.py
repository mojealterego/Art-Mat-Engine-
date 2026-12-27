import unittest

from artmat.section2_counterexample import (
    A1,
    A3,
    A4,
    A5,
    A6,
    ONE,
    Section2Counterexample,
)


class Section2CounterexampleTests(unittest.TestCase):
    def setUp(self):
        self.algebra = Section2Counterexample()

    def test_pp_formula_defines_total_unique_operation(self):
        self.algebra.validate_implicit_operation()
        self.assertEqual(self.algebra.pp_outputs(0), frozenset({A3}))
        for value in range(1, 8):
            self.assertEqual(self.algebra.pp_outputs(value), frozenset({A1}))

    def test_proper_subalgebra_is_closed(self):
        self.algebra.validate_subalgebra_without_a4()

    def test_theta_is_a_congruence_on_the_subalgebra(self):
        self.algebra.validate_theta_congruence()
        self.assertEqual(self.algebra.theta_class(A6), self.algebra.theta_class(ONE))
        self.assertNotEqual(self.algebra.theta_class(A5), self.algebra.theta_class(A6))

    def test_operation_tables_and_invalid_inputs(self):
        self.assertEqual(self.algebra.plus(0, 3), A5)
        self.assertEqual(self.algebra.multiply(A4, A6), ONE)
        self.assertEqual(self.algebra.box(A5), ONE)
        with self.assertRaises(ValueError):
            self.algebra.diamond(8)


if __name__ == "__main__":
    unittest.main()
