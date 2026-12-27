"""Executable finite interpretation of the implicit operations f_{k,n}."""

from __future__ import annotations

from .heyting import TOP, FiniteHeytingAlgebra, HeytingElement


def implicit_operation_f_kn(
    algebra: FiniteHeytingAlgebra, k: int, value: HeytingElement
) -> HeytingElement:
    """Evaluate f_{k,n} exactly as characterized in Corollary 3.8.

    Preconditions: n >= 3 and 1 <= k <= n - 1.
    For 0 < x < e, the result is TOP when x has at most k atoms below it,
    otherwise e. For x in {0, e, TOP}, the result is TOP.
    """
    n = len(algebra.atoms)
    if n < 3:
        raise ValueError("The paper defines this family for n >= 3")
    if not 1 <= k <= n - 1:
        raise ValueError(f"k must satisfy 1 <= k <= {n - 1}")
    if not algebra.contains(value):
        raise ValueError("Input is not an element of the supplied algebra")

    if value is TOP or value == algebra.bottom or value == algebra.e:
        return TOP

    atom_count = len(algebra.atoms_below(value))
    return TOP if atom_count <= k else algebra.e
