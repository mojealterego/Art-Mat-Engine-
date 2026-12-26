"""Exact finite Heyting algebras A_n from Carai et al. (2026).

A_n consists of all subsets of an n-element atom set plus a fresh greatest
element TOP. The full subset e is the second greatest element, so e != TOP.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import FrozenSet, Hashable, Iterable, TypeAlias

Atom: TypeAlias = Hashable
HeytingElement: TypeAlias = FrozenSet[Atom] | "_Top"


@dataclass(frozen=True, slots=True)
class _Top:
    """Fresh greatest element, distinct from the full powerset element."""


TOP = _Top()


@dataclass(frozen=True, slots=True)
class FiniteHeytingAlgebra:
    """The finite Heyting algebra A_n over a non-empty finite atom set."""

    atoms: tuple[Atom, ...]

    def __post_init__(self) -> None:
        if not self.atoms:
            raise ValueError("A_n requires at least one atom")
        if len(set(self.atoms)) != len(self.atoms):
            raise ValueError("Atoms must be unique")
        try:
            hash(TOP)
            for atom in self.atoms:
                hash(atom)
        except TypeError as exc:
            raise TypeError("Atoms must be hashable") from exc

    @property
    def bottom(self) -> HeytingElement:
        return frozenset()

    @property
    def one(self) -> HeytingElement:
        return TOP

    @property
    def e(self) -> HeytingElement:
        return frozenset(self.atoms)

    @property
    def elements(self) -> tuple[HeytingElement, ...]:
        subsets = tuple(
            frozenset(self.atoms[i] for i in range(len(self.atoms)) if mask & (1 << i))
            for mask in range(1 << len(self.atoms))
        )
        return (*subsets, TOP)

    def contains(self, value: object) -> bool:
        if value is TOP:
            return True
        return isinstance(value, frozenset) and value.issubset(frozenset(self.atoms))

    def _require(self, value: HeytingElement) -> None:
        if not self.contains(value):
            raise ValueError(f"Element {value!r} does not belong to this algebra")

    def leq(self, left: HeytingElement, right: HeytingElement) -> bool:
        self._require(left)
        self._require(right)
        if right is TOP or left is TOP:
            return left is right or right is TOP
        return left.issubset(right)

    def meet(self, left: HeytingElement, right: HeytingElement) -> HeytingElement:
        self._require(left)
        self._require(right)
        if left is TOP:
            return right
        if right is TOP:
            return left
        return left.intersection(right)

    def join(self, left: HeytingElement, right: HeytingElement) -> HeytingElement:
        self._require(left)
        self._require(right)
        if left is TOP or right is TOP:
            return TOP
        return left.union(right)

    def implication(self, left: HeytingElement, right: HeytingElement) -> HeytingElement:
        """Return the greatest z such that left meet z <= right."""
        self._require(left)
        self._require(right)
        if left is TOP:
            return right
        if right is TOP or left.issubset(right):
            return TOP
        return frozenset((set(self.atoms) - set(left)) | set(right))

    def negate(self, value: HeytingElement) -> HeytingElement:
        return self.implication(value, self.bottom)

    def atoms_below(self, value: HeytingElement) -> frozenset[HeytingElement]:
        self._require(value)
        if value is TOP:
            return frozenset(frozenset({atom}) for atom in self.atoms)
        return frozenset(frozenset({atom}) for atom in value)

    def automorphism(self, permutation: dict[Atom, Atom]) -> dict[HeytingElement, HeytingElement]:
        """Construct the automorphism induced by a permutation of the atoms."""
        if set(permutation) != set(self.atoms) or set(permutation.values()) != set(self.atoms):
            raise ValueError("Mapping must be a permutation of the complete atom set")
        result: dict[HeytingElement, HeytingElement] = {
            TOP: TOP,
            frozenset(): frozenset(),
        }
        for element in self.elements:
            if element is not TOP:
                result[element] = frozenset(permutation[a] for a in element)
        return result

    def validate_heyting_laws(self) -> None:
        """Exhaustively validate bounded distributive lattice and Heyting laws."""
        values = self.elements
        for a in values:
            if self.meet(a, self.one) != a or self.join(a, self.bottom) != a:
                raise AssertionError("Bounded lattice identity failed")
            for b in values:
                if self.meet(a, b) != self.meet(b, a):
                    raise AssertionError("Meet commutativity failed")
                if self.join(a, b) != self.join(b, a):
                    raise AssertionError("Join commutativity failed")
                for c in values:
                    if self.meet(self.meet(a, b), c) != self.meet(a, self.meet(b, c)):
                        raise AssertionError("Meet associativity failed")
                    if self.join(self.join(a, b), c) != self.join(a, self.join(b, c)):
                        raise AssertionError("Join associativity failed")
                    if self.meet(a, self.join(b, c)) != self.join(
                        self.meet(a, b), self.meet(a, c)
                    ):
                        raise AssertionError("Distributivity failed")
                for z in values:
                    lhs = self.leq(self.meet(a, z), b)
                    rhs = self.leq(z, self.implication(a, b))
                    if lhs != rhs:
                        raise AssertionError("Heyting adjunction failed")
