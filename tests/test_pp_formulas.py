import unittest

from artmat import FiniteHeytingAlgebra, TOP, implicit_operation_f_kn
from artmat.pp_formulas import (
    build_phi_witness,
    d_term,
    enumerate_psi_outputs_exhaustive,
    evaluate_psi,
    phi_formula_outputs,
    proposition_3_7_outputs,
    psi_possible_outputs,
    validate_phi_characterization,
    validate_phi_witness,
)


class Section3PpFormulaTests(unittest.TestCase):
    def test_literal_psi_evaluator_matches_exhaustive_oracle_on_a3(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        for x in algebra.elements:
            for m in range(1, 3):
                with self.subTest(x=x, m=m):
                    self.assertEqual(
                        psi_possible_outputs(algebra, m, x),
                        enumerate_psi_outputs_exhaustive(algebra, m, x),
                    )

    def test_phi_formula_matches_proposition_3_7_for_every_a3_input(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        for k in (1, 2):
            with self.subTest(k=k):
                validate_phi_characterization(algebra, k)
                for x in algebra.elements:
                    outputs = phi_formula_outputs(algebra, k, x)
                    self.assertEqual(
                        outputs,
                        proposition_3_7_outputs(algebra, k, x),
                    )
                    for y in outputs:
                        witness = build_phi_witness(algebra, k, x, y)
                        validate_phi_witness(algebra, k, x, witness)

    def test_phi_formula_matches_characterization_for_a4_and_a5(self):
        for atoms in (
            ("a", "b", "c", "d"),
            ("a", "b", "c", "d", "e"),
        ):
            algebra = FiniteHeytingAlgebra(atoms)
            for k in range(1, len(atoms)):
                with self.subTest(n=len(atoms), k=k):
                    validate_phi_characterization(algebra, k)
                    for x in algebra.elements:
                        for y in phi_formula_outputs(algebra, k, x):
                            witness = build_phi_witness(algebra, k, x, y)
                            validate_phi_witness(algebra, k, x, witness)

    def test_concrete_existential_witnesses_satisfy_all_formula_blocks(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c", "d"))
        cases = (
            (frozenset(), 2, TOP),
            (TOP, 2, TOP),
            (algebra.e, 2, TOP),
            (frozenset({"a"}), 2, TOP),
            (frozenset({"a", "b"}), 2, TOP),
            (frozenset({"a", "b", "c"}), 2, algebra.e),
        )
        for x, k, y in cases:
            with self.subTest(x=x, k=k, y=y):
                witness = build_phi_witness(algebra, k, x, y)
                validate_phi_witness(algebra, k, x, witness)
                self.assertEqual(witness.output, y)

    def test_psi_output_case_split(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c", "d"))
        self.assertEqual(
            psi_possible_outputs(algebra, 1, frozenset({"a", "b"})),
            frozenset((algebra.e,)),
        )
        self.assertEqual(
            psi_possible_outputs(algebra, 2, frozenset({"a", "b"})),
            frozenset((TOP,)),
        )
        self.assertEqual(
            psi_possible_outputs(algebra, 2, frozenset({"a"})),
            frozenset((algebra.e, TOP)),
        )
        self.assertEqual(
            psi_possible_outputs(algebra, 2, frozenset({"a", "b", "c"})),
            frozenset((algebra.e,)),
        )
        self.assertEqual(
            psi_possible_outputs(algebra, 2, frozenset({"a", "b", "c", "d"})),
            frozenset((TOP,)),
        )

    def test_invalid_formula_parameters_and_witnesses_fail_closed(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        with self.assertRaises(ValueError):
            phi_formula_outputs(algebra, 0, frozenset())
        with self.assertRaises(ValueError):
            phi_formula_outputs(algebra, 3, frozenset())
        with self.assertRaises(ValueError):
            evaluate_psi(algebra, 1, frozenset(), ())
        with self.assertRaises(ValueError):
            enumerate_psi_outputs_exhaustive(algebra, 1, frozenset(), max_assignments=0)
        with self.assertRaises(ValueError):
            build_phi_witness(algebra, 1, frozenset(), frozenset())
        small_algebra = FiniteHeytingAlgebra(("a", "b"))
        with self.assertRaises(ValueError):
            phi_formula_outputs(small_algebra, 1, small_algebra.bottom)

    def test_d_term_and_boundary_outputs(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c"))
        self.assertIs(d_term(algebra, algebra.bottom), TOP)
        self.assertEqual(d_term(algebra, frozenset({"a"})), algebra.e)
        self.assertIs(d_term(algebra, TOP), TOP)
        for k in (1, 2):
            for x in algebra.elements:
                self.assertEqual(
                    phi_formula_outputs(algebra, k, x),
                    frozenset((implicit_operation_f_kn(algebra, k, x),)),
                )

    def test_exhaustive_search_guard(self):
        algebra = FiniteHeytingAlgebra(("a", "b", "c", "d"))
        with self.assertRaises(ValueError):
            enumerate_psi_outputs_exhaustive(
                algebra, 1, frozenset({"a"}), max_assignments=100
            )


if __name__ == "__main__":
    unittest.main()
