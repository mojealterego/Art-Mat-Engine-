"""Finite congruence-preservation and extension witnesses for B_n.

For a finite Heyting algebra, congruences correspond to lattice filters via
a ~ b iff (a -> b) meet (b -> a) belongs to the filter. Every filter of a
finite lattice is principal. This module enumerates those congruences from
their generators, verifies them against the operation tables, and checks
finite instances of the extension argument used in Section 3.
"""

from __future__ import annotations

from dataclasses import dataclass

from .expanded_algebras import ExpandedHeytingAlgebra
from .finite_universal_algebra import Element, FiniteAlgebra, Partition

_BASE_ARITIES = {
    "meet": 2,
    "join": 2,
    "implication": 2,
    "zero": 0,
    "one": 0,
}


@dataclass(frozen=True, slots=True)
class CongruenceExtensionWitness:
    """A full-algebra congruence restricting to a selected local congruence."""

    subalgebra_index: int
    subalgebra_carrier: tuple[Element, ...]
    local_congruence: Partition
    target_congruence: Partition
    principal_filter_generator: Element


@dataclass(frozen=True, slots=True)
class CongruencePreservationReport:
    """Exhaustive finite C3 evidence for one concrete B_n."""

    n: int
    candidate_subsets_examined: int
    subalgebra_count: int
    target_reduct_congruence_count: int
    target_expanded_congruence_count: int
    local_congruence_count: int
    locally_preserved_count: int
    extension_witnesses: tuple[CongruenceExtensionWitness, ...]

    @property
    def congruence_preservation_verified(self) -> bool:
        return (
            self.target_reduct_congruence_count == self.target_expanded_congruence_count
            and self.local_congruence_count == self.locally_preserved_count
        )

    @property
    def extension_property_verified(self) -> bool:
        return len(self.extension_witnesses) == self.local_congruence_count

    @property
    def passed(self) -> bool:
        return self.congruence_preservation_verified and self.extension_property_verified


def _validate_base_signature(algebra: FiniteAlgebra) -> None:
    if not isinstance(algebra, FiniteAlgebra):
        raise TypeError("algebra must be a FiniteAlgebra")
    actual = {operation.name: operation.arity for operation in algebra.operations}
    if actual != _BASE_ARITIES:
        raise ValueError(
            "A Heyting reduct must contain exactly meet, join, implication, zero and one"
        )

    carrier = algebra.carrier
    zero = algebra.apply("zero")
    one = algebra.apply("one")

    def leq(left: Element, right: Element) -> bool:
        return algebra.apply("meet", left, right) == left

    for left in carrier:
        if (
            algebra.apply("meet", left, one) != left
            or algebra.apply("join", left, zero) != left
            or algebra.apply("meet", left, zero) != zero
            or algebra.apply("join", left, one) != one
            or algebra.apply("meet", left, left) != left
            or algebra.apply("join", left, left) != left
        ):
            raise ValueError("The supplied operation tables are not a bounded lattice")
        for right in carrier:
            if (
                algebra.apply("meet", left, right) != algebra.apply("meet", right, left)
                or algebra.apply("join", left, right) != algebra.apply("join", right, left)
                or algebra.apply("meet", left, algebra.apply("join", left, right)) != left
                or algebra.apply("join", left, algebra.apply("meet", left, right)) != left
            ):
                raise ValueError("The supplied operation tables violate lattice laws")
            for third in carrier:
                if (
                    algebra.apply(
                        "meet",
                        algebra.apply("meet", left, right),
                        third,
                    )
                    != algebra.apply(
                        "meet",
                        left,
                        algebra.apply("meet", right, third),
                    )
                    or algebra.apply(
                        "join",
                        algebra.apply("join", left, right),
                        third,
                    )
                    != algebra.apply(
                        "join",
                        left,
                        algebra.apply("join", right, third),
                    )
                    or algebra.apply(
                        "meet",
                        left,
                        algebra.apply("join", right, third),
                    )
                    != algebra.apply(
                        "join",
                        algebra.apply("meet", left, right),
                        algebra.apply("meet", left, third),
                    )
                    or algebra.apply(
                        "join",
                        left,
                        algebra.apply("meet", right, third),
                    )
                    != algebra.apply(
                        "meet",
                        algebra.apply("join", left, right),
                        algebra.apply("join", left, third),
                    )
                ):
                    raise ValueError(
                        "The supplied operation tables violate distributive-lattice laws"
                    )
                antecedent = algebra.apply("meet", left, third)
                consequent = algebra.apply("implication", left, right)
                if leq(antecedent, right) != leq(third, consequent):
                    raise ValueError("The implication operation violates Heyting adjunction")


def _partition_key(partition: Partition) -> frozenset[frozenset[Element]]:
    return frozenset(frozenset(block) for block in partition)


def _restrict_partition(partition: Partition, subset: frozenset[Element]) -> Partition:
    return tuple(frozenset(block & subset) for block in partition if block & subset)


def enumerate_heyting_congruences(
    algebra: FiniteAlgebra,
) -> tuple[tuple[Partition, Element], ...]:
    """Enumerate all congruences by the principal-filter correspondence.

    In a finite lattice every filter is principal. The generator g induces
    the relation a ~ b iff g <= (a -> b) meet (b -> a). Operation-table
    validation guards against accidental use with a non-Heyting signature.
    """
    _validate_base_signature(algebra)
    carrier = algebra.carrier
    result: dict[frozenset[frozenset[Element]], tuple[Partition, Element]] = {}

    for generator in carrier:

        def equivalent(left: Element, right: Element, *, principal: Element = generator) -> bool:
            forward = algebra.apply("implication", left, right)
            backward = algebra.apply("implication", right, left)
            mutual_implication = algebra.apply("meet", forward, backward)
            return algebra.apply("meet", principal, mutual_implication) == principal

        blocks: list[frozenset[Element]] = []
        unseen = set(carrier)
        while unseen:
            representative = next(value for value in carrier if value in unseen)
            block = frozenset(value for value in carrier if equivalent(representative, value))
            if not block or not block.issubset(unseen):
                raise AssertionError(
                    "Principal-filter relation did not form an equivalence partition"
                )
            blocks.append(block)
            unseen.difference_update(block)

        partition = tuple(blocks)
        if not algebra.is_congruence(partition):
            raise AssertionError(
                f"Principal-filter generator {generator!r} did not induce a congruence"
            )
        result.setdefault(_partition_key(partition), (partition, generator))

    return tuple(result.values())


def _reduct_on_carrier(
    expanded: ExpandedHeytingAlgebra,
    carrier: tuple[Element, ...],
) -> FiniteAlgebra:
    base_operations = tuple(
        operation for operation in expanded.operations if operation.name in _BASE_ARITIES
    )
    return FiniteAlgebra(carrier, base_operations)


def validate_finite_congruence_properties(
    expanded: ExpandedHeytingAlgebra,
    *,
    max_candidate_subsets: int = 250_000,
    max_subalgebras: int = 10_000,
    max_local_congruences: int = 100_000,
) -> CongruencePreservationReport:
    """Verify C3 on every subalgebra of a concrete finite B_n.

    For every C <= B_n, this checks that each congruence of C's Heyting
    reduct is compatible with every added operation and is the restriction
    of a congruence of the full Heyting reduct A_n. Each extension is also
    checked against the complete B_n signature.

    The search is exhaustive over subalgebras and principal-filter
    congruences. Explicit limits fail closed; no truncated result is returned.
    """
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    if (
        isinstance(max_candidate_subsets, bool)
        or not isinstance(max_candidate_subsets, int)
        or max_candidate_subsets < 1
    ):
        raise ValueError("max_candidate_subsets must be a positive integer")
    if (
        isinstance(max_subalgebras, bool)
        or not isinstance(max_subalgebras, int)
        or max_subalgebras < 1
    ):
        raise ValueError("max_subalgebras must be a positive integer")
    if (
        isinstance(max_local_congruences, bool)
        or not isinstance(max_local_congruences, int)
        or max_local_congruences < 1
    ):
        raise ValueError("max_local_congruences must be a positive integer")

    expanded.validate()
    full_carrier = expanded.carrier
    candidate_subsets = (1 << len(full_carrier)) - 1
    if candidate_subsets > max_candidate_subsets:
        raise ValueError(
            f"Exhaustive C3 check would inspect {candidate_subsets} candidate subsets; "
            f"limit is {max_candidate_subsets}"
        )

    full_reduct = _reduct_on_carrier(expanded, full_carrier)
    full_congruences = enumerate_heyting_congruences(full_reduct)

    preserved_full_count = 0
    for partition, generator in full_congruences:
        if not expanded.structure.is_congruence(partition):
            raise AssertionError(
                "An A_n congruence is not preserved by the B_n expansion; "
                f"principal generator={generator!r}"
            )
        preserved_full_count += 1

    subalgebras = expanded.structure.enumerate_subalgebras()
    if len(subalgebras) > max_subalgebras:
        raise ValueError(
            f"Exhaustive C3 check found {len(subalgebras)} subalgebras; limit is {max_subalgebras}"
        )

    witnesses: list[CongruenceExtensionWitness] = []
    local_count = 0
    preserved_local_count = 0

    for subalgebra_index, subset in enumerate(subalgebras):
        carrier = tuple(value for value in full_carrier if value in subset)
        local_reduct = _reduct_on_carrier(expanded, carrier)
        local_congruences = enumerate_heyting_congruences(local_reduct)

        if local_count + len(local_congruences) > max_local_congruences:
            raise ValueError(
                f"Exhaustive C3 check exceeded max_local_congruences={max_local_congruences}"
            )

        subset_key = frozenset(subset)
        for local_partition, _local_generator in local_congruences:
            local_count += 1

            if not expanded.structure.is_congruence(local_partition, carrier):
                raise AssertionError(
                    "A congruence of a Heyting subalgebra is not preserved by "
                    f"the B_n operations (subalgebra index {subalgebra_index})"
                )
            preserved_local_count += 1

            expected = _partition_key(local_partition)
            extension = next(
                (
                    (target_partition, target_generator)
                    for target_partition, target_generator in full_congruences
                    if _partition_key(_restrict_partition(target_partition, subset_key)) == expected
                ),
                None,
            )
            if extension is None:
                raise AssertionError(
                    "No full A_n congruence extends a local Heyting congruence "
                    f"(subalgebra index {subalgebra_index})"
                )

            target_partition, target_generator = extension
            if not expanded.structure.is_congruence(target_partition):
                raise AssertionError("The selected extension witness is not a congruence of B_n")
            if _partition_key(_restrict_partition(target_partition, subset_key)) != expected:
                raise AssertionError(
                    "The extension witness does not restrict to the requested congruence"
                )

            witnesses.append(
                CongruenceExtensionWitness(
                    subalgebra_index=subalgebra_index,
                    subalgebra_carrier=carrier,
                    local_congruence=local_partition,
                    target_congruence=target_partition,
                    principal_filter_generator=target_generator,
                )
            )

    report = CongruencePreservationReport(
        n=expanded.n,
        candidate_subsets_examined=candidate_subsets,
        subalgebra_count=len(subalgebras),
        target_reduct_congruence_count=len(full_congruences),
        target_expanded_congruence_count=preserved_full_count,
        local_congruence_count=local_count,
        locally_preserved_count=preserved_local_count,
        extension_witnesses=tuple(witnesses),
    )
    if not report.passed:
        raise AssertionError("The finite C3 acceptance checks did not all pass")
    return report
