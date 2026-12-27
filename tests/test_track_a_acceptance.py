"""Deterministic generated and independent-oracle acceptance tests for Track A."""

from __future__ import annotations

import random
import unittest
from itertools import product

from artmat import (
    TOP,
    FiniteAlgebra,
    FiniteHeytingAlgebra,
    FiniteOperation,
    bell_number,
    validate_automorphism,
    validate_embedding,
    validate_homomorphism,
)


def encode(value, atoms):
    if value is TOP:
        return None
    return sum(1 << index for index, atom in enumerate(atoms) if atom in value)


def oracle_le(left, right):
    if right is None:
        return True
    if left is None:
        return False
    return left & ~right == 0


def oracle_meet(left, right):
    if left is None:
        return right
    if right is None:
        return left
    return left & right


def oracle_join(left, right):
    if left is None or right is None:
        return None
    return left | right


def truth_table_implication(left, right, n):
    """Independent oracle: find the greatest z satisfying left meet z <= right."""
    carrier = (*range(1 << n), None)
    admissible = [
        candidate for candidate in carrier if oracle_le(oracle_meet(left, candidate), right)
    ]
    greatest = [
        candidate
        for candidate in admissible
        if all(oracle_le(other, candidate) for other in admissible)
    ]
    if len(greatest) != 1:
        raise AssertionError(f"Truth-table oracle found {len(greatest)} greatest candidates")
    return greatest[0]


def restricted_growth_strings(size):
    """Independent set-partition enumeration via restricted-growth strings."""
    if size < 1:
        return

    def extend(prefix, maximum):
        if len(prefix) == size:
            yield tuple(prefix)
            return
        for label in range(maximum + 2):
            yield from extend((*prefix, label), max(maximum, label))

    yield from extend((0,), 0)


def partition_from_labels(carrier, labels):
    blocks = {}
    for value, label in zip(carrier, labels, strict=True):
        blocks.setdefault(label, set()).add(value)
    return tuple(frozenset(block) for block in blocks.values())


def normalize_partition(partition):
    return frozenset(frozenset(block) for block in partition)


def oracle_is_congruence(algebra, partition):
    """Pairwise compatibility oracle, independent of production is_congruence."""
    block_of = {value: index for index, block in enumerate(partition) for value in block}
    if set(block_of) != set(algebra.carrier):
        return False
    if sum(len(block) for block in partition) != len(algebra.carrier):
        return False
    for operation in algebra.operations:
        tuples = tuple(product(algebra.carrier, repeat=operation.arity))
        for left_args in tuples:
            for right_args in tuples:
                arguments_equivalent = all(
                    block_of[left] == block_of[right]
                    for left, right in zip(left_args, right_args, strict=True)
                )
                if arguments_equivalent:
                    left_result = operation.apply(left_args)
                    right_result = operation.apply(right_args)
                    if block_of[left_result] != block_of[right_result]:
                        return False
    return True


def chain_algebra(labels):
    bottom = labels[0]
    top = labels[-1]
    rank = {value: index for index, value in enumerate(labels)}
    return FiniteAlgebra(
        tuple(labels),
        (
            FiniteOperation("bottom", 0, lambda _args, value=bottom: value),
            FiniteOperation("top", 0, lambda _args, value=top: value),
            FiniteOperation("meet", 2, lambda args: min(args, key=rank.__getitem__)),
            FiniteOperation("join", 2, lambda args: max(args, key=rank.__getitem__)),
        ),
    )


class TrackA5PropertyOracleTests(unittest.TestCase):
    def test_seeded_generated_algebras_match_independent_bitmask_truth_tables(self):
        rng = random.Random(0xA57A7)
        generated_cases = 120
        checked_pairs = 0
        checked_triples = 0

        for case in range(generated_cases):
            n = rng.randint(1, 6)
            labels = [f"case-{case}-atom-{index}" for index in range(n)]
            rng.shuffle(labels)
            atoms = tuple(labels)
            algebra = FiniteHeytingAlgebra(atoms)
            codes = (*range(1 << n), None)
            values = [
                frozenset(
                    atom
                    for index, atom in enumerate(atoms)
                    if code is not None and code & (1 << index)
                )
                if code is not None
                else TOP
                for code in codes
            ]

            for _ in range(14):
                left, right = rng.choice(values), rng.choice(values)
                a, b = encode(left, atoms), encode(right, atoms)
                self.assertEqual(algebra.leq(left, right), oracle_le(a, b))
                expected_meet = oracle_meet(a, b)
                expected_join = oracle_join(a, b)
                self.assertEqual(encode(algebra.meet(left, right), atoms), expected_meet)
                self.assertEqual(encode(algebra.join(left, right), atoms), expected_join)
                self.assertEqual(
                    encode(algebra.implication(left, right), atoms),
                    truth_table_implication(a, b, n),
                )
                checked_pairs += 1

            for _ in range(10):
                left, middle, right = (rng.choice(values) for _ in range(3))
                a, b, c = (encode(value, atoms) for value in (left, middle, right))
                lhs = oracle_le(oracle_meet(a, c), b)
                rhs = oracle_le(c, truth_table_implication(a, b, n))
                self.assertEqual(lhs, rhs)
                checked_triples += 1

        self.assertEqual(generated_cases, 120)
        self.assertEqual(checked_pairs, 1680)
        self.assertEqual(checked_triples, 1200)

    def test_exhaustive_small_carriers_match_truth_table_implication(self):
        for n in range(1, 5):
            atoms = tuple(f"a{index}" for index in range(n))
            algebra = FiniteHeytingAlgebra(atoms)
            codes = (*range(1 << n), None)
            for left_code, right_code in product(codes, repeat=2):
                left = (
                    TOP
                    if left_code is None
                    else frozenset(atom for i, atom in enumerate(atoms) if left_code & (1 << i))
                )
                right = (
                    TOP
                    if right_code is None
                    else frozenset(atom for i, atom in enumerate(atoms) if right_code & (1 << i))
                )
                self.assertEqual(
                    encode(algebra.implication(left, right), atoms),
                    truth_table_implication(left_code, right_code, n),
                )


class TrackA6CongruenceQuotientTests(unittest.TestCase):
    def test_bell_numbers_and_guard_reject_before_partition_generation(self):
        self.assertEqual(
            [bell_number(n) for n in range(8)],
            [1, 1, 2, 5, 15, 52, 203, 877],
        )
        algebra = chain_algebra(tuple(range(5)))
        with self.assertRaisesRegex(ValueError, "52 set partitions; limit is 10"):
            algebra.enumerate_congruences(max_partitions=10)
        with self.assertRaisesRegex(ValueError, "52 set partitions; limit is 10"):
            algebra.enumerate_homomorphic_images(max_partitions=10)
        for invalid in (0, -1, True, 1.5):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                algebra.enumerate_congruences(max_partitions=invalid)
        self.assertEqual(len(algebra.enumerate_congruences(max_partitions=None)), 16)

        eleven = chain_algebra(tuple(range(11)))
        with self.assertRaisesRegex(ValueError, "678570 set partitions; limit is 250000"):
            eleven.enumerate_congruences()
        with self.assertRaisesRegex(ValueError, "678570 set partitions; limit is 250000"):
            eleven.enumerate_homomorphic_images()

    def test_generated_congruence_sets_match_independent_partition_oracle(self):
        generated = (
            chain_algebra((0, 1, 2)),
            chain_algebra(("bottom", "middle", "top")),
            FiniteAlgebra(
                (0, 1, 2),
                (
                    FiniteOperation("zero", 0, lambda _args: 0),
                    FiniteOperation("square", 1, lambda args: args[0] * args[0] % 3),
                    FiniteOperation("add", 2, lambda args: (args[0] + args[1]) % 3),
                ),
            ),
        )
        for algebra in generated:
            expected = {
                normalize_partition(partition)
                for labels in restricted_growth_strings(len(algebra.carrier))
                if oracle_is_congruence(
                    algebra,
                    (partition := partition_from_labels(algebra.carrier, labels)),
                )
            }
            actual_partitions = algebra.enumerate_congruences(max_partitions=100)
            actual = {normalize_partition(partition) for partition in actual_partitions}
            self.assertEqual(actual, expected)

            for partition in actual_partitions:
                quotient = algebra.quotient(partition)
                projection = {value: quotient.project(value) for value in algebra.carrier}
                self.assertEqual(set(projection.values()), set(quotient.algebra.carrier))
                for operation in algebra.operations:
                    for arguments in product(algebra.carrier, repeat=operation.arity):
                        quotient_arguments = tuple(projection[value] for value in arguments)
                        self.assertEqual(
                            quotient.algebra.apply(operation.name, *quotient_arguments),
                            projection[operation.apply(arguments)],
                        )


class TrackA7MapValidatorTests(unittest.TestCase):
    def setUp(self):
        self.source = chain_algebra((0, 1, 2))
        self.target = chain_algebra(("low", "high"))
        self.embedding_source = chain_algebra(("lo", "hi"))
        self.embedding_target = chain_algebra(("bottom", "middle", "top"))

    def test_valid_homomorphism_embedding_and_automorphism(self):
        surjective = {0: "low", 1: "low", 2: "high"}
        self.assertTrue(validate_homomorphism(self.source, self.target, surjective))
        with self.assertRaisesRegex(ValueError, "injective"):
            validate_embedding(self.source, self.target, surjective)

        embedding = {"lo": "bottom", "hi": "top"}
        self.assertTrue(
            validate_homomorphism(self.embedding_source, self.embedding_target, embedding)
        )
        self.assertTrue(validate_embedding(self.embedding_source, self.embedding_target, embedding))
        identity = {value: value for value in self.source.carrier}
        self.assertTrue(validate_automorphism(self.source, identity))

    def test_invalid_maps_and_signature_mismatch_fail_closed(self):
        identity = {value: value for value in self.source.carrier}
        with self.assertRaisesRegex(ValueError, "every source element"):
            validate_homomorphism(self.source, self.source, {0: 0, 1: 1})
        with self.assertRaisesRegex(ValueError, "every source element"):
            validate_homomorphism(self.source, self.source, {0: 0, 1: 1, 2: 2, 3: 0})
        with self.assertRaisesRegex(ValueError, "signature"):
            validate_homomorphism(self.source, FiniteAlgebra((0, 1, 2), ()), identity)
        with self.assertRaisesRegex(ValueError, "operation"):
            validate_homomorphism(self.source, self.source, {0: 0, 1: 2, 2: 1})
        with self.assertRaisesRegex(ValueError, "surjective|injective|operation"):
            validate_automorphism(self.source, {0: 2, 1: 1, 2: 0})
        with self.assertRaises(TypeError):
            validate_homomorphism(self.source, self.source, [(0, 0), (1, 1), (2, 2)])


if __name__ == "__main__":
    unittest.main()
