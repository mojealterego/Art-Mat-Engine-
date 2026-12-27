"""Finite representations of the expanded Heyting algebras B_n.

For n >= 3, F_n consists of the unary implicit operations f_{k,n}
(1 <= k <= n-1). The language L_{F_n} extends the Heyting signature
{meet, join, implication, 0, 1} with one unary symbol l_f for each member
of F_n. B_n is the expansion A_n[L_{F_n}] on the unchanged carrier A_n.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .finite_universal_algebra import FiniteAlgebra, FiniteOperation
from .heyting import FiniteHeytingAlgebra, HeytingElement
from .implicit_operations import implicit_operation_f_kn


@dataclass(frozen=True, slots=True)
class OperationSymbol:
    """A named operation symbol in a finite algebraic language."""

    name: str
    arity: int
    family: Literal["heyting", "implicit"]
    k: int | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Operation symbol name must be non-empty")
        if isinstance(self.arity, bool) or not isinstance(self.arity, int) or self.arity < 0:
            raise ValueError("Operation arity must be a non-negative integer")
        if self.family not in ("heyting", "implicit"):
            raise ValueError("Operation symbol family must be 'heyting' or 'implicit'")
        if self.family == "heyting" and self.k is not None:
            raise ValueError("Base Heyting symbols cannot carry an implicit-operation index")
        if self.family == "implicit":
            if self.arity != 1:
                raise ValueError("Every symbol added by F_n must be unary")
            if isinstance(self.k, bool) or not isinstance(self.k, int) or self.k < 1:
                raise ValueError("An implicit symbol requires a positive integer k")


_BASE_HEYTING_SYMBOLS = (
    OperationSymbol("meet", 2, "heyting"),
    OperationSymbol("join", 2, "heyting"),
    OperationSymbol("implication", 2, "heyting"),
    OperationSymbol("zero", 0, "heyting"),
    OperationSymbol("one", 0, "heyting"),
)


def _validate_n(n: int) -> None:
    if isinstance(n, bool) or not isinstance(n, int) or n < 3:
        raise ValueError("The family F_n is defined here only for integer n >= 3")


@dataclass(frozen=True, slots=True)
class LanguageLFN:
    """The finite signature L_{F_n} for one fixed n >= 3."""

    n: int

    def __post_init__(self) -> None:
        _validate_n(self.n)

    @property
    def base_symbols(self) -> tuple[OperationSymbol, ...]:
        return _BASE_HEYTING_SYMBOLS

    @property
    def implicit_symbols(self) -> tuple[OperationSymbol, ...]:
        return tuple(
            OperationSymbol(f"l_f_{k}_{self.n}", 1, "implicit", k) for k in range(1, self.n)
        )

    @property
    def symbols(self) -> tuple[OperationSymbol, ...]:
        return (*self.base_symbols, *self.implicit_symbols)

    def symbol_for(self, k: int) -> OperationSymbol:
        if isinstance(k, bool) or not isinstance(k, int) or not 1 <= k < self.n:
            raise ValueError(f"k must satisfy 1 <= k <= {self.n - 1}")
        return self.implicit_symbols[k - 1]


def language_l_fn(n: int) -> LanguageLFN:
    """Return L_{F_n} = L union {l_f : f in F_n}."""
    return LanguageLFN(n)


@dataclass(frozen=True, slots=True)
class ExpandedHeytingAlgebra:
    """The concrete finite expansion B_n = A_n[L_{F_n}]."""

    reduct: FiniteHeytingAlgebra
    language: LanguageLFN
    structure: FiniteAlgebra

    def __post_init__(self) -> None:
        if not isinstance(self.reduct, FiniteHeytingAlgebra):
            raise TypeError("reduct must be a FiniteHeytingAlgebra")
        if not isinstance(self.language, LanguageLFN):
            raise TypeError("language must be a LanguageLFN")
        if not isinstance(self.structure, FiniteAlgebra):
            raise TypeError("structure must be a FiniteAlgebra")
        if len(self.reduct.atoms) != self.language.n:
            raise ValueError("The language index n must equal the number of atoms in A_n")
        if self.structure.carrier != self.reduct.elements:
            raise ValueError("B_n must have exactly the unchanged carrier of A_n")
        expected = tuple((symbol.name, symbol.arity) for symbol in self.language.symbols)
        actual = tuple((operation.name, operation.arity) for operation in self.structure.operations)
        if actual != expected:
            raise ValueError(
                "The algebra operation table does not match the complete L_{F_n} signature"
            )

    @property
    def n(self) -> int:
        return self.language.n

    @property
    def carrier(self) -> tuple[HeytingElement, ...]:
        return self.structure.carrier

    @property
    def operations(self) -> tuple[FiniteOperation, ...]:
        return self.structure.operations

    def apply(self, symbol_name: str, *arguments: HeytingElement) -> HeytingElement:
        """Interpret one symbol, checking arity and carrier membership."""
        return self.structure.apply(symbol_name, *arguments)

    def apply_implicit(self, k: int, value: HeytingElement) -> HeytingElement:
        """Evaluate the interpretation of l_{f_{k,n}} in B_n."""
        symbol = self.language.symbol_for(k)
        return self.apply(symbol.name, value)

    def validate(self) -> None:
        """Exhaustively check reduct preservation, totality and F_n interpretations."""
        if self.carrier != self.reduct.elements:
            raise AssertionError("Expanded algebra changed the A_n carrier")

        for value in self.carrier:
            if self.apply("zero") != self.reduct.bottom:
                raise AssertionError("The zero constant is interpreted incorrectly")
            if self.apply("one") != self.reduct.one:
                raise AssertionError("The one constant is interpreted incorrectly")
            for other in self.carrier:
                if self.apply("meet", value, other) != self.reduct.meet(value, other):
                    raise AssertionError("The meet reduct operation changed")
                if self.apply("join", value, other) != self.reduct.join(value, other):
                    raise AssertionError("The join reduct operation changed")
                if self.apply("implication", value, other) != self.reduct.implication(value, other):
                    raise AssertionError("The implication reduct operation changed")

        carrier_set = set(self.carrier)
        for k in range(1, self.n):
            symbol = self.language.symbol_for(k)
            operation = self.structure.operation(symbol.name)
            if operation.arity != 1:
                raise AssertionError(f"{symbol.name} must be unary")
            for value in self.carrier:
                result = self.apply_implicit(k, value)
                if result not in carrier_set:
                    raise AssertionError(f"{symbol.name} is not total on the carrier")
                expected = implicit_operation_f_kn(self.reduct, k, value)
                if result != expected:
                    raise AssertionError(f"{symbol.name} does not interpret f_{{{k},{self.n}}}")


def build_b_n(reduct: FiniteHeytingAlgebra) -> ExpandedHeytingAlgebra:
    """Construct the exact finite expansion B_n = A_n[L_{F_n}].

    The carrier is unchanged. Each added unary symbol is interpreted by the
    total operation supplied by Corollary 3.8.
    """
    if not isinstance(reduct, FiniteHeytingAlgebra):
        raise TypeError("reduct must be a FiniteHeytingAlgebra")
    n = len(reduct.atoms)
    language = language_l_fn(n)

    operations = [
        FiniteOperation("meet", 2, lambda args, algebra=reduct: algebra.meet(args[0], args[1])),
        FiniteOperation("join", 2, lambda args, algebra=reduct: algebra.join(args[0], args[1])),
        FiniteOperation(
            "implication",
            2,
            lambda args, algebra=reduct: algebra.implication(args[0], args[1]),
        ),
        FiniteOperation("zero", 0, lambda _args, algebra=reduct: algebra.bottom),
        FiniteOperation("one", 0, lambda _args, algebra=reduct: algebra.one),
    ]
    for k in range(1, n):
        symbol = language.symbol_for(k)
        operations.append(
            FiniteOperation(
                symbol.name,
                1,
                lambda args, algebra=reduct, index=k: implicit_operation_f_kn(
                    algebra, index, args[0]
                ),
            )
        )

    structure = FiniteAlgebra(reduct.elements, tuple(operations))
    expanded = ExpandedHeytingAlgebra(reduct, language, structure)
    expanded.validate()
    return expanded
