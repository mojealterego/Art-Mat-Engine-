import unittest

from artmat.finite_universal_algebra import FiniteAlgebra, FiniteOperation
from artmat.section2_counterexample import (
    A1,
    A2,
    A3,
    A4,
    A5,
    A6,
    ELEMENTS,
    ONE,
    SUBALGEBRA_WITHOUT_A4,
    ZERO,
    Section2Counterexample,
)
from artmat.section2_quotient_obstruction import (
    build_section2_quotient_obstruction,
    pp_outputs,
)


class ImplicitDefinabilityRegressionTests(unittest.TestCase):
    """Negative regressions for the false implication: implicit => CP."""

    def setUp(self):
        self.model = Section2Counterexample()
        self.reduct = self.model.as_finite_algebra()
        self.certificate = build_section2_quotient_obstruction()

    @staticmethod
    def theta_on_c():
        return (
            frozenset((ZERO,)),
            frozenset((A1,)),
            frozenset((A2,)),
            frozenset((A3,)),
            frozenset((A5,)),
            frozenset((A6, ONE)),
        )

    def test_pp_formula_is_total_and_unique_on_original_algebra(self):
        self.model.validate_implicit_operation()
        for value in ELEMENTS:
            expected = A3 if value == ZERO else A1
            self.assertEqual(self.model.pp_outputs(value), frozenset((expected,)))

    def test_theta_is_congruence_on_c_but_not_when_extended_to_a(self):
        theta_c = self.theta_on_c()
        subalgebra = self.reduct.subalgebra(SUBALGEBRA_WITHOUT_A4)
        self.assertTrue(subalgebra.is_congruence(theta_c))

        # Add a4 as a singleton to obtain a partition of the whole carrier.
        theta_a = (*theta_c, frozenset((A4,)))
        self.assertFalse(self.reduct.is_congruence(theta_a))

        # The failure is witnessed by multiplication:
        # a4 * a6 = 1, but a4 * 1 = 0, and 1 is theta-equivalent to a6.
        self.assertEqual(self.model.multiply(A4, A6), ONE)
        self.assertEqual(self.model.multiply(A4, ONE), ZERO)
        self.assertNotEqual(self.model.theta_class(ONE), self.model.theta_class(ZERO))

    def test_adding_implicit_operation_preserves_theta_on_c(self):
        expanded = FiniteAlgebra(
            carrier=ELEMENTS,
            operations=(
                *self.reduct.operations,
                FiniteOperation(
                    "implicit_f",
                    1,
                    lambda arguments: self.model.implicit_operation(arguments[0]),
                ),
            ),
        )
        c_expanded = expanded.subalgebra(SUBALGEBRA_WITHOUT_A4)
        self.assertTrue(c_expanded.is_congruence(self.theta_on_c()))

    def test_pp_definedness_does_not_survive_as_quotient_operation_value(self):
        quotient = self.certificate.quotient_result.algebra
        self.assertEqual(len(quotient.carrier), 6)

        # The formula still defines one and only one output for every input.
        for value, expected in self.certificate.pp_outputs_by_input:
            self.assertEqual(pp_outputs(quotient, value), frozenset((expected,)))

        # Nevertheless, the inherited function symbol disagrees with that
        # pp-defined output at zero, excluding this quotient from the pp class.
        zero = self.certificate.zero_class
        pp_value = pp_outputs(quotient, zero)
        inherited_value = quotient.apply("implicit_f", zero)
        self.assertEqual(pp_value, frozenset((self.certificate.top_class,)))
        self.assertEqual(
            inherited_value,
            self.certificate.quotient_result.project(A3),
        )
        self.assertNotEqual(inherited_value, next(iter(pp_value)))


if __name__ == "__main__":
    unittest.main()
