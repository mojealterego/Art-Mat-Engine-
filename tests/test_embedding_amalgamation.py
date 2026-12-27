import itertools
import unittest

from artmat.embedding_amalgamation import (
    build_atom_permutation_automorphism,
    build_embedding_automorphism_witness,
    build_finite_amalgamation_witness,
    build_pointwise_stabilizer_automorphism,
    build_trivial_amalgamation_witness,
)
from artmat.expanded_algebras import build_b_n
from artmat.finite_universal_algebra import FiniteAlgebra, FiniteOperation
from artmat.heyting import FiniteHeytingAlgebra


def atom_permutations(expanded):
    labels = expanded.reduct.atoms
    identity = {atom: atom for atom in labels}
    rotate_one = {atom: labels[(index + 1) % len(labels)] for index, atom in enumerate(labels)}
    rotate_two = {atom: labels[(index + 2) % len(labels)] for index, atom in enumerate(labels)}
    return (identity, rotate_one, rotate_two)


class EmbeddingAmalgamationTests(unittest.TestCase):
    def test_all_atom_permutations_induce_expanded_b3_b4_automorphisms(self):
        for n in (3, 4):
            expanded = build_b_n(FiniteHeytingAlgebra(tuple(range(n))))
            count = 0
            for values in itertools.permutations(expanded.reduct.atoms):
                permutation = dict(zip(expanded.reduct.atoms, values, strict=True))
                with self.subTest(n=n, permutation=permutation):
                    witness = build_atom_permutation_automorphism(expanded, permutation)
                    self.assertTrue(witness.is_automorphism)
                    self.assertEqual(
                        {witness.image(value) for value in expanded.carrier},
                        set(expanded.carrier),
                    )
                    count += 1
            self.assertEqual(count, 6 if n == 3 else 24)

    def test_proposition_3_13_i_fixes_every_subalgebra_and_moves_each_eligible_b(self):
        expected_counts = {3: 24, 4: 160}
        for n in (3, 4):
            expanded = build_b_n(FiniteHeytingAlgebra(tuple(range(n))))
            subalgebras = expanded.structure.enumerate_subalgebras()
            count = 0
            for subset in subalgebras:
                for value in expanded.carrier:
                    if value in subset or value == expanded.reduct.e:
                        continue
                    with self.subTest(n=n, subset_size=len(subset), value=value):
                        witness = build_pointwise_stabilizer_automorphism(expanded, subset, value)
                        self.assertTrue(witness.is_automorphism)
                        self.assertEqual(
                            set(witness.fixed_elements),
                            set(subset),
                        )
                        self.assertTrue(all(witness.image(item) == item for item in subset))
                        self.assertNotEqual(witness.image(value), value)
                        count += 1
            self.assertEqual(count, expected_counts[n])

    def test_proposition_3_13_ii_conjugates_multiple_embedding_pairs(self):
        expected_cases = {3: 18, 4: 48}
        for n in (3, 4):
            expanded = build_b_n(FiniteHeytingAlgebra(tuple(range(n))))
            maps = [
                dict(build_atom_permutation_automorphism(expanded, permutation).element_mapping)
                for permutation in atom_permutations(expanded)
            ]
            cases = 0
            for subset in expanded.structure.enumerate_subalgebras():
                source = expanded.structure.subalgebra(subset)
                for first_index, second_index in ((0, 1), (1, 2), (2, 0)):
                    first = {value: maps[first_index][value] for value in source.carrier}
                    second = {value: maps[second_index][value] for value in source.carrier}
                    with self.subTest(
                        n=n,
                        source_size=len(source.carrier),
                        first=first_index,
                        second=second_index,
                    ):
                        witness = build_embedding_automorphism_witness(
                            expanded, source, first, second
                        )
                        self.assertTrue(witness.commutes)
                        self.assertTrue(witness.automorphism.is_automorphism)
                        for value in source.carrier:
                            self.assertEqual(
                                witness.automorphism.image(second[value]),
                                first[value],
                            )
                        cases += 1
            self.assertEqual(cases, expected_cases[n])

    def test_finite_amalgamation_witnesses_for_all_b3_b4_subalgebra_pairs(self):
        expected_diagrams = {3: 36, 4: 256}
        for n in (3, 4):
            expanded = build_b_n(FiniteHeytingAlgebra(tuple(range(n))))
            maps = [
                dict(build_atom_permutation_automorphism(expanded, permutation).element_mapping)
                for permutation in atom_permutations(expanded)
            ]
            subalgebras = expanded.structure.enumerate_subalgebras()
            diagrams = 0
            for left_base in subalgebras:
                for right_base in subalgebras:
                    source_carrier = frozenset(left_base & right_base)
                    source = expanded.structure.subalgebra(source_carrier)
                    left_index, right_index = 1, 2
                    left_target = frozenset(maps[left_index][value] for value in left_base)
                    right_target = frozenset(maps[right_index][value] for value in right_base)
                    left_embedding = {value: maps[left_index][value] for value in source.carrier}
                    right_embedding = {value: maps[right_index][value] for value in source.carrier}
                    with self.subTest(
                        n=n,
                        left_size=len(left_base),
                        right_size=len(right_base),
                    ):
                        witness = build_finite_amalgamation_witness(
                            expanded,
                            source,
                            left_target,
                            right_target,
                            left_embedding,
                            right_embedding,
                        )
                        self.assertTrue(witness.commutes)
                        self.assertEqual(witness.target_carrier, expanded.carrier)
                        self.assertTrue(witness.conjugating_automorphism.is_automorphism)
                    diagrams += 1
            self.assertEqual(diagrams, expected_diagrams[n])

    def test_trivial_one_element_amalgamation_branch(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))

        def trivial_algebra(token):
            operations = tuple(
                FiniteOperation(
                    operation.name,
                    operation.arity,
                    lambda _arguments, value=token: value,
                )
                for operation in expanded.operations
            )
            return FiniteAlgebra((token,), operations)

        source = trivial_algebra("source")
        left = trivial_algebra("left")
        right = trivial_algebra("right")
        witness = build_trivial_amalgamation_witness(
            expanded,
            source,
            left,
            right,
            {"source": "left"},
            {"source": "right"},
        )

        self.assertTrue(witness.commutes)
        self.assertEqual(len(witness.target_algebra.carrier), 1)
        self.assertEqual(
            {operation.name for operation in witness.target_algebra.operations},
            {operation.name for operation in expanded.operations},
        )
        with self.assertRaises(ValueError):
            build_trivial_amalgamation_witness(
                expanded,
                expanded.structure,
                left,
                right,
                {value: "left" for value in expanded.carrier},
                {value: "right" for value in expanded.carrier},
            )

    def test_invalid_permutations_subalgebras_and_embeddings_fail_closed(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        atoms = expanded.reduct.atoms
        with self.assertRaises(ValueError):
            build_atom_permutation_automorphism(
                expanded,
                {atoms[0]: atoms[0], atoms[1]: atoms[0], atoms[2]: atoms[2]},
            )
        with self.assertRaises(ValueError):
            build_pointwise_stabilizer_automorphism(
                expanded, frozenset({expanded.reduct.bottom}), atoms[0]
            )
        subalgebra = expanded.structure.subalgebra(expanded.structure.carrier)
        noninjective = {value: expanded.reduct.bottom for value in subalgebra.carrier}
        with self.assertRaises(ValueError):
            build_embedding_automorphism_witness(expanded, subalgebra, noninjective, noninjective)
        with self.assertRaises(ValueError):
            build_finite_amalgamation_witness(
                expanded,
                subalgebra,
                frozenset({expanded.reduct.bottom}),
                frozenset(expanded.carrier),
                {value: value for value in subalgebra.carrier},
                {value: value for value in subalgebra.carrier},
            )


if __name__ == "__main__":
    unittest.main()
