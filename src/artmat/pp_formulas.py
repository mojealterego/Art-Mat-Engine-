"""Executable semantics for the pp formulas phi_{k,n} in Section 3.

The formula is evaluated through its exact Heyting terms and existential
witnesses. A combinatorial witness constructor avoids exponential blind
search for larger finite carriers; a separate exhaustive oracle is provided
for small carriers and is used as an independent regression check.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Iterable

from .heyting import FiniteHeytingAlgebra, HeytingElement, TOP
from .implicit_operations import implicit_operation_f_kn


@dataclass(frozen=True, slots=True)
class PsiWitness:
    """Witness tuple for one instance of psi_{m,n}(x,y,...)."""

    output: HeytingElement
    z_values: tuple[HeytingElement, ...]


@dataclass(frozen=True, slots=True)
class PhiWitness:
    """Witnesses for every existential block in phi_{k,n}(x,y)."""

    output: HeytingElement
    w_values: tuple[HeytingElement, ...]
    z_values_by_m: tuple[tuple[int, tuple[HeytingElement, ...]], ...]


def _validate_parameters(
    algebra: FiniteHeytingAlgebra, m: int
) -> None:
    n = len(algebra.atoms)
    if n < 3:
        raise ValueError("The paper's pp formula family requires n >= 3")
    if not 1 <= m <= n - 1:
        raise ValueError(f"m must satisfy 1 <= m <= {n - 1}")


def _require_element(algebra: FiniteHeytingAlgebra, value: HeytingElement) -> None:
    if not algebra.contains(value):
        raise ValueError("The value is not an element of the supplied A_n")


def d_term(algebra: FiniteHeytingAlgebra, value: HeytingElement) -> HeytingElement:
    """Evaluate d(x) = x join not-x."""
    _require_element(algebra, value)
    return algebra.join(value, algebra.negate(value))


def evaluate_psi(
    algebra: FiniteHeytingAlgebra,
    m: int,
    x: HeytingElement,
    z_values: Iterable[HeytingElement],
) -> HeytingElement | None:
    """Evaluate psi_{m,n} for a concrete existential witness tuple.

    Return the uniquely prescribed y when every conjunct holds, otherwise
    return None. The final conjunct is evaluated literally as the disjunction
    of the two Heyting terms from the paper.
    """
    _validate_parameters(algebra, m)
    _require_element(algebra, x)
    zs = tuple(z_values)
    n = len(algebra.atoms)
    if len(zs) != n + 1:
        raise ValueError(f"psi_{m,n} requires exactly {n + 1} witness elements")
    for value in zs:
        _require_element(algebra, value)

    dx = d_term(algebra, x)
    if any(d_term(algebra, value) != dx for value in zs):
        return None

    s = algebra.bottom
    for value in zs:
        s = algebra.join(s, value)

    y = algebra.join(
        dx,
        algebra.negate(algebra.negate(algebra.join(x, s))),
    )

    left = algebra.implication(s, x)
    for i in range(m + 1):
        for j in range(i + 1, m + 1):
            left = algebra.meet(
                left,
                algebra.negate(algebra.meet(zs[i], zs[j])),
            )

    right = algebra.implication(s, algebra.negate(x))
    for i in range(m + 1, n + 1):
        for j in range(i + 1, n + 1):
            right = algebra.meet(
                right,
                algebra.negate(algebra.meet(zs[i], zs[j])),
            )

    condition = algebra.join(left, right)
    return y if condition is TOP else None


def _singleton_atoms(values: Iterable[object]) -> tuple[HeytingElement, ...]:
    return tuple(frozenset((value,)) for value in values)


def _construct_psi_witness(
    algebra: FiniteHeytingAlgebra,
    m: int,
    x: HeytingElement,
    target: HeytingElement,
) -> PsiWitness:
    """Construct and then literally validate a witness for one psi output."""
    _validate_parameters(algebra, m)
    _require_element(algebra, x)
    _require_element(algebra, target)
    n = len(algebra.atoms)
    e = algebra.e
    zero = algebra.bottom
    atoms = algebra.atoms
    zs: list[HeytingElement]

    if x is TOP or x == zero:
        if target is not TOP:
            raise ValueError("Boundary inputs 0 and 1 only admit output 1")
        zs = [zero] * (n + 1)
    elif x == e:
        if target is not TOP:
            raise ValueError("The input e only admits output 1")
        atom_values = _singleton_atoms(atoms)
        zs = [*atom_values, atom_values[0]]
    else:
        inside_atoms = tuple(atom for atom in atoms if atom in x)
        outside_atoms = tuple(atom for atom in atoms if atom not in x)
        p = len(inside_atoms)
        if not inside_atoms or not outside_atoms:
            raise AssertionError("A non-boundary element must be a proper non-empty subset")

        if p > m:
            if target != e:
                raise ValueError("When p > m, psi only admits output e")
            first = _singleton_atoms(inside_atoms[: m + 1])
            filler = first[0]
            zs = [*first, *([filler] * (n - m))]
        elif p == m:
            if target is not TOP:
                raise ValueError("When p = m, psi only admits output 1")
            outside = _singleton_atoms(outside_atoms)
            filler = outside[0]
            zs = [*([filler] * (m + 1)), *outside]
        else:
            if target not in (e, TOP):
                raise ValueError("When p < m, psi admits only e or 1")
            outside = _singleton_atoms(outside_atoms)
            suffix_size = n - m
            suffix = list(outside[:suffix_size])
            if len(suffix) != suffix_size:
                raise AssertionError("Insufficient complement atoms for suffix witness")
            filler = suffix[0]
            prefix = [filler] * (m + 1)
            if target is TOP:
                missing = list(outside[suffix_size:])
                if len(missing) > len(prefix) - 1:
                    raise AssertionError("Insufficient prefix slots for a top witness")
                prefix[1 : 1 + len(missing)] = missing
            zs = [*prefix, *suffix]

    output = evaluate_psi(algebra, m, x, zs)
    if output is None:
        raise AssertionError("The constructed tuple does not satisfy the pp formula")
    if output != target:
        raise AssertionError(
            f"Constructed psi witness returned {output!r}, expected {target!r}"
        )
    return PsiWitness(output=output, z_values=tuple(zs))


def psi_witnesses(
    algebra: FiniteHeytingAlgebra, m: int, x: HeytingElement
) -> tuple[PsiWitness, ...]:
    """Return one verified witness for every possible psi_{m,n}(x, y, ...).

    The output cases follow from the formula's two disjointness alternatives:
    the first m+1 witnesses must fit disjointly below x, or the final n-m
    witnesses must fit disjointly below not-x. When p < m, both e and 1 can
    occur, depending on whether the full complement is covered.
    """
    _validate_parameters(algebra, m)
    _require_element(algebra, x)
    n = len(algebra.atoms)
    e = algebra.e

    if x is TOP or x == algebra.bottom or x == e:
        return (_construct_psi_witness(algebra, m, x, TOP),)

    atom_count = len(x)
    if atom_count > m:
        outputs = (e,)
    elif atom_count == m:
        outputs = (TOP,)
    else:
        outputs = (e, TOP)

    return tuple(_construct_psi_witness(algebra, m, x, value) for value in outputs)


def psi_possible_outputs(
    algebra: FiniteHeytingAlgebra, m: int, x: HeytingElement
) -> frozenset[HeytingElement]:
    """Return the exact finite output set of psi_{m,n} for the supplied x."""
    return frozenset(witness.output for witness in psi_witnesses(algebra, m, x))


def phi_formula_outputs(
    algebra: FiniteHeytingAlgebra, k: int, x: HeytingElement
) -> frozenset[HeytingElement]:
    """Evaluate the existential-positive relation phi_{k,n}(x,y).

    For each m, psi_{m,n} has its own independent existential z-block and w_m.
    The final y is the join of all selected w_m values.
    """
    n = len(algebra.atoms)
    if n < 3:
        raise ValueError("The paper's pp formula family requires n >= 3")
    if not 1 <= k <= n - 1:
        raise ValueError(f"k must satisfy 1 <= k <= {n - 1}")
    _require_element(algebra, x)

    per_m = tuple(
        tuple(psi_possible_outputs(algebra, m, x))
        for m in range(1, k + 1)
    )
    outputs: set[HeytingElement] = set()
    for selected in product(*per_m):
        y = algebra.bottom
        for value in selected:
            y = algebra.join(y, value)
        outputs.add(y)
    return frozenset(outputs)


def build_phi_witness(
    algebra: FiniteHeytingAlgebra,
    k: int,
    x: HeytingElement,
    y: HeytingElement,
) -> PhiWitness:
    """Construct a full existential witness for phi_{k,n}(x,y)."""
    possible = phi_formula_outputs(algebra, k, x)
    if y not in possible:
        raise ValueError("The requested y does not satisfy phi_{k,n}(x,y)")
    per_m = tuple(psi_witnesses(algebra, m, x) for m in range(1, k + 1))
    for selected in product(*per_m):
        combined = algebra.bottom
        for witness in selected:
            combined = algebra.join(combined, witness.output)
        if combined == y:
            result = PhiWitness(
                output=y,
                w_values=tuple(witness.output for witness in selected),
                z_values_by_m=tuple(
                    (m, witness.z_values)
                    for m, witness in enumerate(selected, start=1)
                ),
            )
            validate_phi_witness(algebra, k, x, result)
            return result
    raise AssertionError("No combined witness found for a reported pp output")


def validate_phi_witness(
    algebra: FiniteHeytingAlgebra,
    k: int,
    x: HeytingElement,
    witness: PhiWitness,
) -> None:
    """Re-evaluate every psi block and the final join equation."""
    n = len(algebra.atoms)
    if not 1 <= k <= n - 1:
        raise ValueError(f"k must satisfy 1 <= k <= {n - 1}")
    if len(witness.w_values) != k or len(witness.z_values_by_m) != k:
        raise AssertionError("A phi witness must contain exactly k psi blocks")
    join_value = algebra.bottom
    for expected_m, (actual_m, zs), expected_w in zip(
        range(1, k + 1), witness.z_values_by_m, witness.w_values, strict=True
    ):
        if actual_m != expected_m:
            raise AssertionError("The phi witness contains a missing or reordered psi block")
        actual_w = evaluate_psi(algebra, actual_m, x, zs)
        if actual_w is None or actual_w != expected_w:
            raise AssertionError("A psi witness does not satisfy its defining formula")
        join_value = algebra.join(join_value, actual_w)
    if join_value != witness.output:
        raise AssertionError("The final equation y = join(w_1,...,w_k) failed")


def enumerate_psi_outputs_exhaustive(
    algebra: FiniteHeytingAlgebra,
    m: int,
    x: HeytingElement,
    *,
    max_assignments: int = 1_000_000,
) -> frozenset[HeytingElement]:
    """Literal brute-force existential oracle for small finite A_n.

    The guard prevents accidental exponential work on large carriers. This
    independent oracle is intended for n=3 and similarly small finite models.
    """
    _validate_parameters(algebra, m)
    _require_element(algebra, x)
    if max_assignments <= 0:
        raise ValueError("max_assignments must be positive")

    dx = d_term(algebra, x)
    eligible = tuple(value for value in algebra.elements if d_term(algebra, value) == dx)
    estimated = len(eligible) ** (len(algebra.atoms) + 1)
    if estimated > max_assignments:
        raise ValueError(
            f"Exhaustive psi search needs {estimated} assignments; "
            f"limit is {max_assignments}"
        )

    outputs: set[HeytingElement] = set()
    for zs in product(eligible, repeat=len(algebra.atoms) + 1):
        value = evaluate_psi(algebra, m, x, zs)
        if value is not None:
            outputs.add(value)
    return frozenset(outputs)


def proposition_3_7_outputs(
    algebra: FiniteHeytingAlgebra, k: int, x: HeytingElement
) -> frozenset[HeytingElement]:
    """Return the output set stated by Proposition 3.7."""
    n = len(algebra.atoms)
    if n < 3:
        raise ValueError("The paper's result requires n >= 3")
    if not 1 <= k <= n - 1:
        raise ValueError(f"k must satisfy 1 <= k <= {n - 1}")
    _require_element(algebra, x)

    if x is TOP or x == algebra.bottom or x == algebra.e:
        return frozenset((TOP,))
    return frozenset((TOP if len(algebra.atoms_below(x)) <= k else algebra.e,))


def validate_phi_characterization(
    algebra: FiniteHeytingAlgebra, k: int
) -> None:
    """Compare the executable pp formula with Proposition 3.7 for all x."""
    for x in algebra.elements:
        actual = phi_formula_outputs(algebra, k, x)
        expected = proposition_3_7_outputs(algebra, k, x)
        if actual != expected:
            raise AssertionError(
                f"phi_{{{k},{len(algebra.atoms)}}} at {x!r} produced "
                f"{actual!r}, expected {expected!r}"
            )
        characterized = implicit_operation_f_kn(algebra, k, x)
        if actual != frozenset((characterized,)):
            raise AssertionError(
                "The pp formula and the independent Corollary 3.8 evaluator disagree"
            )
