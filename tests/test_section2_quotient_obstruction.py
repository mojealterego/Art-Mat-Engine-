import unittest

from artmat.section2_counterexample import (
    A1,
    A3,
    A5,
    A6,
    ONE,
    ZERO,
    Section2Counterexample,
)
from artmat.section2_quotient_obstruction import (
    build_section2_quotient_obstruction,
    pp_outputs,
)


class Section2QuotientObstructionTests(unittest.TestCase):
    def setUp(self):
        self.certificate = build_section2_quotient_obstruction()

    def test_theta_is_a_congruence_of_the_expanded_subalgebra(self):
        self.certificate.validate()
        self.assertEqual(len(self.certificate.quotient_result.algebra.carrier), 6)

    def test_pp_formula_is_total_and_unique_on_the_quotient(self):
        quotient = self.certificate.quotient_result.algebra
        for value, expected in self.certificate.pp_outputs_by_input:
            self.assertEqual(pp_outputs(quotient, value), frozenset({expected}))

    def test_pp_formula_at_zero_returns_top_class(self):
        self.assertEqual(
            self.certificate.pp_defined_output,
            self.certificate.top_class,
        )
        self.assertEqual(
            self.certificate.diamond_witness_class,
            self.certificate.top_class,
        )

    def test_stored_witness_satisfies_the_pp_equation(self):
        quotient = self.certificate.quotient_result.algebra
        self.assertEqual(
            quotient.apply(
                "plus",
                self.certificate.zero_class,
                self.certificate.top_class,
            ),
            quotient.apply(
                "diamond",
                self.certificate.diamond_witness_class,
            ),
        )

    def test_inherited_operation_at_zero_returns_a3_class(self):
        self.assertEqual(
            self.certificate.inherited_operation_output,
            self.certificate.quotient_result.project(A3),
        )
        self.assertNotEqual(
            self.certificate.inherited_operation_output,
            self.certificate.pp_defined_output,
        )

    def test_paper_operation_on_a_has_expected_boundary_values(self):
        model = Section2Counterexample()
        self.assertEqual(model.implicit_operation(ZERO), A3)
        for value in (A1, 2, A3, A5, A6, ONE):
            self.assertEqual(model.implicit_operation(value), A1)

    def test_invalid_pp_input_is_rejected(self):
        quotient = self.certificate.quotient_result.algebra
        with self.assertRaises(ValueError):
            pp_outputs(quotient, frozenset({-1}))


if __name__ == "__main__":
    unittest.main()
