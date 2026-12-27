import unittest
from dataclasses import replace

from artmat import (
    TOP,
    build_no_simple_beth_companion_certificate,
)
from artmat.simple_beth_companion import (
    C5_PROOF_DEPENDENCIES,
)


class SimpleBethCompanionTests(unittest.TestCase):
    def test_atom_generated_subalgebra_is_a2_for_every_atom_in_n3_through_n6(self):
        for n in range(3, 7):
            for atom_index in range(n):
                with self.subTest(n=n, atom_index=atom_index):
                    certificate = build_no_simple_beth_companion_certificate(
                        n, atom_index=atom_index
                    )
                    witness = certificate.atom_witness
                    self.assertEqual(len(witness.carrier), 5)
                    self.assertEqual(witness.carrier.count(TOP), 1)
                    self.assertEqual(
                        set(witness.carrier),
                        {
                            frozenset(),
                            witness.atom,
                            witness.negated_atom,
                            witness.second_top,
                            TOP,
                        },
                    )
                    self.assertTrue(certificate.conditional_contradiction_verified)

    def test_corollary_3_8_values_are_one_and_e(self):
        for n in range(3, 7):
            with self.subTest(n=n):
                certificate = build_no_simple_beth_companion_certificate(n)
                self.assertIs(certificate.implicit_value_at_atom, TOP)
                self.assertEqual(
                    certificate.implicit_value_at_negated_atom,
                    certificate.atom_witness.second_top,
                )
                self.assertNotEqual(
                    certificate.implicit_value_at_negated_atom,
                    certificate.implicit_value_at_atom,
                )

    def test_a2_atom_swap_is_an_automorphism_of_the_heyting_reduct(self):
        for n in range(3, 7):
            with self.subTest(n=n):
                certificate = build_no_simple_beth_companion_certificate(n)
                witness = certificate.atom_witness
                sigma = dict(witness.atom_swap)
                self.assertEqual(sigma[witness.atom], witness.negated_atom)
                self.assertEqual(sigma[witness.negated_atom], witness.atom)
                self.assertIs(sigma[TOP], TOP)
                self.assertEqual(sigma[witness.second_top], witness.second_top)

    def test_implicit_operation_naturality_forces_one_not_e(self):
        for n in range(3, 7):
            with self.subTest(n=n):
                certificate = build_no_simple_beth_companion_certificate(n)
                conflict = certificate.naturality_contradiction
                self.assertIs(conflict.value_at_atom, TOP)
                self.assertEqual(
                    conflict.required_value_at_negated_atom,
                    certificate.atom_witness.second_top,
                )
                self.assertIs(conflict.naturality_forced_value_at_negated_atom, TOP)
                self.assertTrue(conflict.is_contradiction)

    def test_proof_trace_keeps_finite_checks_separate_from_published_dependencies(self):
        certificate = build_no_simple_beth_companion_certificate(3)
        scopes = {step.scope for step in certificate.proof_steps}
        self.assertEqual(
            scopes,
            {"finite_checked", "literature_dependency", "logical_inference"},
        )
        self.assertEqual(
            {dependency.identifier for dependency in certificate.dependencies},
            {dependency.identifier for dependency in C5_PROOF_DEPENDENCIES},
        )
        self.assertTrue(certificate.translated_term_is_nonconstant)
        self.assertFalse(certificate.general_theorem_machine_proved)
        self.assertTrue(
            any(
                dependency.identifier == "BASE-THEOREM-11.7"
                for dependency in certificate.dependencies
            )
        )
        self.assertTrue(
            any(
                dependency.identifier == "BASE-PROPOSITION-10.22-II"
                for dependency in certificate.dependencies
            )
        )

    def test_corrupted_naturality_value_is_rejected(self):
        certificate = build_no_simple_beth_companion_certificate(3)
        bad_conflict = replace(
            certificate.naturality_contradiction,
            naturality_forced_value_at_negated_atom=certificate.atom_witness.second_top,
        )
        with self.assertRaises(AssertionError):
            bad_conflict.validate()

    def test_invalid_parameters_fail_closed(self):
        for n in (0, 1, 2, True, 3.0):
            with self.subTest(n=n), self.assertRaises(ValueError):
                build_no_simple_beth_companion_certificate(n)
        with self.assertRaises(ValueError):
            build_no_simple_beth_companion_certificate(3, atom_index=-1)
        with self.assertRaises(ValueError):
            build_no_simple_beth_companion_certificate(3, atom_index=3)
        with self.assertRaises(TypeError):
            build_no_simple_beth_companion_certificate(3, atom_index=True)


if __name__ == "__main__":
    unittest.main()
