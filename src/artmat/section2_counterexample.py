"""Finite Section 2 counterexample from Carai et al. (2026).

The carrier is the eight-element chain 0 < a1 < ... < a6 < 1.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product

from .finite_universal_algebra import FiniteAlgebra, FiniteOperation

ZERO, A1, A2, A3, A4, A5, A6, ONE = range(8)
ELEMENTS = tuple(range(8))
SUBALGEBRA_WITHOUT_A4 = frozenset(x for x in ELEMENTS if x != A4)


@dataclass(frozen=True, slots=True)
class Section2Counterexample:
    """The expanded Heyting chain A used in Theorem 2.1."""

    def meet(self, left: int, right: int) -> int:
        self._check(left, right)
        return min(left, right)

    def join(self, left: int, right: int) -> int:
        self._check(left, right)
        return max(left, right)

    def implication(self, left: int, right: int) -> int:
        self._check(left, right)
        return ONE if left <= right else right

    def plus(self, left: int, right: int) -> int:
        self._check(left, right)
        if left == ZERO and right in (A6, ONE):
            return A6
        if left == ZERO and right == A3:
            return A5
        if (left == ZERO and right not in (A3, A6, ONE)) or (left != ZERO and right != A1):
            return A2
        if left != ZERO and right == A1:
            return A1
        raise AssertionError("The operation table is not exhaustive")

    def multiply(self, left: int, right: int) -> int:
        self._check(left, right)
        return ONE if (left, right) == (A4, A6) else ZERO

    def box(self, value: int) -> int:
        self._check(value)
        return ONE if value == A5 else ZERO

    def diamond(self, value: int) -> int:
        self._check(value)
        if value in (ZERO, A6, ONE):
            return ONE
        if value in (A1, A2):
            return A1
        if value in (A3, A5):
            return A3
        if value == A4:
            return A5
        raise AssertionError("The operation table is not exhaustive")

    @staticmethod
    def _check(*values: int) -> None:
        if any(not isinstance(value, int) or value not in ELEMENTS for value in values):
            raise ValueError("Argument is not in the eight-element chain")

    def implicit_operation(self, value: int) -> int:
        """Evaluate the total operation defined by the paper's pp formula on A."""
        self._check(value)
        return A3 if value == ZERO else A1

    def as_finite_algebra(self) -> FiniteAlgebra:
        """Expose A as a complete finite signature for generic UA algorithms."""
        return FiniteAlgebra(
            carrier=ELEMENTS,
            operations=(
                FiniteOperation("bottom", 0, lambda _args: ZERO),
                FiniteOperation("top", 0, lambda _args: ONE),
                FiniteOperation("constant_a5", 0, lambda _args: A5),
                FiniteOperation("meet", 2, lambda args: self.meet(*args)),
                FiniteOperation("join", 2, lambda args: self.join(*args)),
                FiniteOperation("implication", 2, lambda args: self.implication(*args)),
                FiniteOperation("plus", 2, lambda args: self.plus(*args)),
                FiniteOperation("multiply", 2, lambda args: self.multiply(*args)),
                FiniteOperation("box", 1, lambda args: self.box(args[0])),
                FiniteOperation("diamond", 1, lambda args: self.diamond(args[0])),
            ),
        )

    def pp_outputs(self, value: int) -> frozenset[int]:
        """All y satisfying exists z: value + y = Diamond(z)."""
        self._check(value)
        return frozenset(
            y for y in ELEMENTS if any(self.plus(value, y) == self.diamond(z) for z in ELEMENTS)
        )

    def validate_implicit_operation(self) -> None:
        """Check totality and uniqueness of the paper's pp-defined operation."""
        for value in ELEMENTS:
            expected = A3 if value == ZERO else A1
            actual = self.pp_outputs(value)
            if actual != frozenset({expected}):
                raise AssertionError(
                    f"pp operation at {value} returned {sorted(actual)}, expected {expected}"
                )

    def validate_subalgebra_without_a4(self) -> None:
        """Check closure of A minus {a4} in the full expanded signature."""
        carrier = SUBALGEBRA_WITHOUT_A4
        for a, b in product(carrier, repeat=2):
            outputs = (
                self.meet(a, b),
                self.join(a, b),
                self.implication(a, b),
                self.plus(a, b),
                self.multiply(a, b),
            )
            if any(value not in carrier for value in outputs):
                raise AssertionError("Binary operation leaves the proposed subalgebra")
        for a in carrier:
            if self.box(a) not in carrier or self.diamond(a) not in carrier:
                raise AssertionError("Unary operation leaves the proposed subalgebra")

    @staticmethod
    def theta_class(value: int) -> int:
        """Canonical representative for theta identifying a6 and 1."""
        if value not in ELEMENTS:
            raise ValueError("Argument is not in the eight-element chain")
        return A6 if value == ONE else value

    def validate_theta_congruence(self) -> None:
        """Check compatibility of theta on A minus {a4}."""
        carrier = SUBALGEBRA_WITHOUT_A4
        equivalent = lambda x, y: self.theta_class(x) == self.theta_class(y)
        for a, b in product(carrier, repeat=2):
            for c, d in product(carrier, repeat=2):
                if equivalent(a, c) and equivalent(b, d):
                    for operation in (
                        self.meet,
                        self.join,
                        self.implication,
                        self.plus,
                        self.multiply,
                    ):
                        if not equivalent(operation(a, b), operation(c, d)):
                            raise AssertionError("Theta is not compatible with a binary operation")
            if equivalent(a, b):
                if not equivalent(self.box(a), self.box(b)):
                    raise AssertionError("Theta is not compatible with Box")
                if not equivalent(self.diamond(a), self.diamond(b)):
                    raise AssertionError("Theta is not compatible with Diamond")
