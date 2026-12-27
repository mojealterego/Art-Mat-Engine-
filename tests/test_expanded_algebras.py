import unittest

from artmat import FiniteHeytingAlgebra, TOP, implicit_operation_f_kn
from artmat.expanded_algebras import (
    ExpandedHeytingAlgebra,
    LanguageLFN,
    build_b_n,
    language_l_fn,
)


class ExpandedAlgebraTests(unittest.TestCase):
    def test_language_extension_contains_exactly_all_required_symbols(self):
        base_names = ("meet", "join", "implication", "zero", "one")
        for n in range(3, 8):
            language = language_l_fn(n)
            self.assertEqual(tuple(symbol.name for symbol in language.base_symbols), base_names)
            self.assertEqual(
                tuple(symbol.k for symbol in language.implicit_symbols),
                tuple(range(1, n)),
            )
            self.assertEqual(
                tuple(symbol.name for symbol in language.symbols),
                (*base_names, *(f"l_f_{k}_{n}" for k in range(1, n))),
            )
            self.assertEqual(
                tuple(symbol.arity for symbol in language.implicit_symbols),
                (1,) * (n - 1),
            )

    def test_b_n_uses_the_unchanged_a_n_carrier_and_complete_signature(self):
        for atoms in (("a", "b", "c"), ("a", "b", "c", "d"), ("a", "b", "c", "d", "e")):
            reduct = FiniteHeytingAlgebra(atoms)
            expanded = build_b_n(reduct)
            with self.subTest(n=len(atoms)):
                self.assertIsInstance(expanded, ExpandedHeytingAlgebra)
                self.assertEqual(expanded.carrier, reduct.elements)
                self.assertEqual(len(expanded.carrier), (1 << len(atoms)) + 1)
                self.assertEqual(
                    tuple((op.name, op.arity) for op in expanded.operations),
                    tuple((symbol.name, symbol.arity) for symbol in expanded.language.symbols),
                )
                self.assertEqual(expanded.n, len(atoms))

    def test_every_added_unary_operation_is_total_and_matches_f_kn(self):
        for atoms in (
            ("a", "b", "c"),
            ("a", "b", "c", "d"),
            ("a", "b", "c", "d", "e"),
        ):
            reduct = FiniteHeytingAlgebra(atoms)
            expanded = build_b_n(reduct)
            for k in range(1, len(atoms)):
                symbol = expanded.language.symbol_for(k)
                operation = expanded.structure.operation(symbol.name)
                self.assertEqual(operation.arity, 1)
                for value in expanded.carrier:
                    with self.subTest(n=len(atoms), k=k, value=value):
                        result = expanded.apply_implicit(k, value)
                        self.assertIn(result, expanded.carrier)
                        self.assertEqual(result, implicit_operation_f_kn(reduct, k, value))

    def test_heyting_reduct_operations_are_preserved(self):
        reduct = FiniteHeytingAlgebra(("a", "b", "c", "d"))
        expanded = build_b_n(reduct)
        self.assertEqual(expanded.apply("zero"), reduct.bottom)
        self.assertIs(expanded.apply("one"), TOP)
        for left in reduct.elements:
            for right in reduct.elements:
                self.assertEqual(expanded.apply("meet", left, right), reduct.meet(left, right))
                self.assertEqual(expanded.apply("join", left, right), reduct.join(left, right))
                self.assertEqual(
                    expanded.apply("implication", left, right),
                    reduct.implication(left, right),
                )

    def test_boundaries_and_thresholds_for_every_k(self):
        reduct = FiniteHeytingAlgebra(("a", "b", "c", "d", "e"))
        expanded = build_b_n(reduct)
        for k in range(1, 5):
            self.assertIs(expanded.apply_implicit(k, reduct.bottom), TOP)
            self.assertIs(expanded.apply_implicit(k, reduct.e), TOP)
            self.assertIs(expanded.apply_implicit(k, TOP), TOP)
            self.assertIs(expanded.apply_implicit(k, frozenset({"a"})), TOP)
            if k < 4:
                value = frozenset(reduct.atoms[: k + 1])
                self.assertEqual(expanded.apply_implicit(k, value), reduct.e)

    def test_invalid_n_and_indices_are_rejected(self):
        for invalid in (0, 2, True, 3.0):
            with self.subTest(n=invalid):
                with self.assertRaises(ValueError):
                    language_l_fn(invalid)
        language = language_l_fn(3)
        for invalid in (0, 3, True, 1.5):
            with self.subTest(k=invalid):
                with self.assertRaises(ValueError):
                    language.symbol_for(invalid)
        with self.assertRaises(ValueError):
            build_b_n(FiniteHeytingAlgebra(("a", "b")))

    def test_apply_rejects_unknown_symbols_wrong_arity_and_foreign_values(self):
        expanded = build_b_n(FiniteHeytingAlgebra(("a", "b", "c")))
        with self.assertRaises(KeyError):
            expanded.apply("missing", frozenset())
        with self.assertRaises(ValueError):
            expanded.apply("meet", frozenset())
        with self.assertRaises(ValueError):
            expanded.apply("l_f_1_3", frozenset(), frozenset())
        with self.assertRaises(ValueError):
            expanded.apply_implicit(1, frozenset({"foreign"}))

    def test_expanded_language_and_model_validate_n_consistency(self):
        reduct = FiniteHeytingAlgebra(("a", "b", "c"))
        self.assertEqual(LanguageLFN(3), language_l_fn(3))
        with self.assertRaises(ValueError):
            ExpandedHeytingAlgebra(
                reduct,
                language_l_fn(4),
                build_b_n(FiniteHeytingAlgebra(("a", "b", "c", "d"))).structure,
            )


if __name__ == "__main__":
    unittest.main()
