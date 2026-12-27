import unittest

from artmat.congruence_properties import (
    enumerate_heyting_congruences,
    validate_finite_congruence_properties,
)
from artmat.expanded_algebras import build_b_n
from artmat.finite_universal_algebra import FiniteAlgebra, FiniteOperation
from artmat.heyting import FiniteHeytingAlgebra

BASE_NAMES = {"meet", "join", "implication", "zero", "one"}


def base_reduct(expanded, carrier):
    return FiniteAlgebra(
        tuple(value for value in expanded.carrier if value in carrier),
        tuple(operation for operation in expanded.operations if operation.name in BASE_NAMES),
    )


def partition_key(partition):
    return frozenset(frozenset(block) for block in partition)


class CongruencePropertiesTests(unittest.TestCase):
    def test_b3_congruence_preservation_and_extension_witnesses(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        report = validate_finite_congruence_properties(expanded)

        self.assertTrue(report.passed)
        self.assertTrue(report.congruence_preservation_verified)
        self.assertTrue(report.extension_property_verified)
        self.assertEqual(report.candidate_subsets_examined, 511)
        self.assertEqual(report.subalgebra_count, 6)
        self.assertEqual(report.target_reduct_congruence_count, 9)
        self.assertEqual(report.target_expanded_congruence_count, 9)
        self.assertEqual(report.local_congruence_count, 29)
        self.assertEqual(report.locally_preserved_count, 29)
        self.assertEqual(len(report.extension_witnesses), 29)

    def test_b4_congruence_preservation_and_extension_witnesses(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c", "d")))
        report = validate_finite_congruence_properties(expanded)

        self.assertTrue(report.passed)
        self.assertEqual(report.candidate_subsets_examined, 131071)
        self.assertEqual(report.subalgebra_count, 16)
        self.assertEqual(report.target_reduct_congruence_count, 17)
        self.assertEqual(report.target_expanded_congruence_count, 17)
        self.assertEqual(report.local_congruence_count, 111)
        self.assertEqual(report.locally_preserved_count, 111)
        self.assertEqual(len(report.extension_witnesses), 111)

    def test_b5_is_rejected_before_exponential_subalgebra_search(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c", "d", "e")))
        with self.assertRaisesRegex(ValueError, "8589934591 candidate subsets"):
            validate_finite_congruence_properties(expanded)

    def test_principal_filter_congruences_match_partition_oracle_on_every_b3_subalgebra(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        for subset in expanded.structure.enumerate_subalgebras():
            with self.subTest(subalgebra_size=len(subset)):
                reduct = base_reduct(expanded, subset)
                by_filter = {
                    partition_key(partition)
                    for partition, _generator in enumerate_heyting_congruences(reduct)
                }
                by_partition = {
                    partition_key(partition) for partition in reduct.enumerate_congruences()
                }
                self.assertEqual(by_filter, by_partition)

    def test_every_extension_witness_restricts_to_its_local_congruence(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        report = validate_finite_congruence_properties(expanded)

        for witness in report.extension_witnesses:
            subset = frozenset(witness.subalgebra_carrier)
            restricted = tuple(
                frozenset(block & subset) for block in witness.target_congruence if block & subset
            )
            self.assertEqual(partition_key(restricted), partition_key(witness.local_congruence))
            self.assertTrue(expanded.structure.is_congruence(witness.target_congruence))
            self.assertTrue(
                expanded.structure.is_congruence(
                    witness.local_congruence,
                    witness.subalgebra_carrier,
                )
            )

    def test_invalid_signature_and_exhaustive_limits_fail_closed(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        wrong = FiniteAlgebra(expanded.carrier, (expanded.operations[0],))
        with self.assertRaises(ValueError):
            enumerate_heyting_congruences(wrong)

        non_heyting = FiniteAlgebra(
            (0, 1),
            (
                FiniteOperation("meet", 2, lambda args: min(args)),
                FiniteOperation("join", 2, lambda args: max(args)),
                FiniteOperation("implication", 2, lambda _args: 0),
                FiniteOperation("zero", 0, lambda _args: 0),
                FiniteOperation("one", 0, lambda _args: 1),
            ),
        )
        with self.assertRaises(ValueError):
            enumerate_heyting_congruences(non_heyting)
        with self.assertRaises(ValueError):
            validate_finite_congruence_properties(expanded, max_candidate_subsets=1)
        with self.assertRaises(ValueError):
            validate_finite_congruence_properties(expanded, max_subalgebras=1)
        with self.assertRaises(ValueError):
            validate_finite_congruence_properties(expanded, max_local_congruences=1)


if __name__ == "__main__":
    unittest.main()
