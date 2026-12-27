"""Exhaustive algorithms for small finite universal algebras.

Operations are total, including nullary operations used for constants.
Enumeration is exponential and intended for finite research witnesses.
"""

from __future__ import annotations

from collections.abc import Callable, Hashable, Iterable, Mapping
from dataclasses import dataclass
from itertools import permutations, product
from typing import TypeAlias

Element: TypeAlias = Hashable
Block: TypeAlias = frozenset[Element]
Partition: TypeAlias = tuple[Block, ...]


@dataclass(frozen=True, slots=True)
class FiniteOperation:
    """A total operation; arguments are passed as a tuple."""

    name: str
    arity: int
    evaluator: Callable[[tuple[Element, ...]], Element]

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Operation name must be non-empty")
        if self.arity < 0:
            raise ValueError("Operation arity cannot be negative")
        if not callable(self.evaluator):
            raise TypeError("Operation evaluator must be callable")

    def apply(self, arguments: tuple[Element, ...]) -> Element:
        if len(arguments) != self.arity:
            raise ValueError(
                f"Operation {self.name!r} expects {self.arity} arguments, received {len(arguments)}"
            )
        return self.evaluator(tuple(arguments))


@dataclass(frozen=True, slots=True)
class QuotientResult:
    """A quotient algebra together with its kernel and element projection."""

    algebra: FiniteAlgebra
    congruence: Partition
    projection: tuple[tuple[Element, Block], ...]

    def project(self, value: Element) -> Block:
        for original, block in self.projection:
            if original == value:
                return block
        raise ValueError(f"Element {value!r} is not in the quotient domain")


@dataclass(frozen=True, slots=True)
class HomomorphicImage:
    """One isomorphism class of quotients and all kernels producing it."""

    algebra: FiniteAlgebra
    kernels: tuple[Partition, ...]


def bell_number(size: int) -> int:
    """Return the Bell number B_size, the exact number of set partitions."""
    if not isinstance(size, int) or isinstance(size, bool) or size < 0:
        raise ValueError("Partition size must be a non-negative integer")
    values = [1]
    for index in range(size):
        values.append(sum(_binomial(index, k) * values[k] for k in range(index + 1)))
    return values[size]


def _binomial(n: int, k: int) -> int:
    """Exact small-integer binomial coefficient without external dependencies."""
    k = min(k, n - k)
    numerator = 1
    denominator = 1
    for step in range(1, k + 1):
        numerator *= n - k + step
        denominator *= step
    return numerator // denominator


@dataclass(frozen=True, slots=True)
class FiniteAlgebra:
    """A finite algebra with a finite, explicitly enumerated signature."""

    carrier: tuple[Element, ...]
    operations: tuple[FiniteOperation, ...]

    def __post_init__(self) -> None:
        if not self.carrier:
            raise ValueError("An algebra carrier must be non-empty")
        try:
            if len(set(self.carrier)) != len(self.carrier):
                raise ValueError("Carrier elements must be unique")
        except TypeError as exc:
            raise TypeError("Carrier elements must be hashable") from exc
        names = [operation.name for operation in self.operations]
        if len(set(names)) != len(names):
            raise ValueError("Operation names must be unique")

        carrier_set = set(self.carrier)
        for operation in self.operations:
            for arguments in product(self.carrier, repeat=operation.arity):
                try:
                    result = operation.apply(arguments)
                except Exception as exc:
                    raise ValueError(
                        f"Operation {operation.name!r} failed on arguments {arguments!r}"
                    ) from exc
                try:
                    is_member = result in carrier_set
                except TypeError as exc:
                    raise ValueError(
                        f"Operation {operation.name!r} returned an unhashable result"
                    ) from exc
                if not is_member:
                    raise ValueError(
                        f"Operation {operation.name!r} is not closed on the carrier: "
                        f"{arguments!r} -> {result!r}"
                    )

    def operation(self, name: str) -> FiniteOperation:
        for operation in self.operations:
            if operation.name == name:
                return operation
        raise KeyError(f"Unknown operation {name!r}")

    def apply(self, name: str, *arguments: Element) -> Element:
        operation = self.operation(name)
        if len(arguments) != operation.arity:
            raise ValueError(
                f"Operation {name!r} expects {operation.arity} arguments, received {len(arguments)}"
            )
        if any(argument not in self.carrier for argument in arguments):
            raise ValueError("An operation argument is outside the algebra carrier")
        return operation.apply(tuple(arguments))

    def is_subalgebra(self, subset: Iterable[Element]) -> bool:
        """Return whether a non-empty subset is closed under every operation."""
        try:
            selected = frozenset(subset)
        except TypeError:
            return False
        if not selected or not selected.issubset(set(self.carrier)):
            return False
        for operation in self.operations:
            for arguments in product(tuple(selected), repeat=operation.arity):
                if operation.apply(arguments) not in selected:
                    return False
        return True

    def generated_subalgebra(self, generators: Iterable[Element]) -> frozenset[Element]:
        """Compute the subalgebra generated by the supplied set (possibly empty)."""
        try:
            current = set(generators)
        except TypeError as exc:
            raise TypeError("Generators must be hashable carrier elements") from exc
        if not current.issubset(set(self.carrier)):
            raise ValueError("A generator is outside the algebra carrier")

        while True:
            expanded = set(current)
            for operation in self.operations:
                for arguments in product(tuple(current), repeat=operation.arity):
                    expanded.add(operation.apply(arguments))
            if expanded == current:
                if not current:
                    raise ValueError(
                        "The empty set generates no non-empty subalgebra "
                        "in a signature without constants"
                    )
                return frozenset(current)
            current = expanded

    def subalgebra(self, subset: Iterable[Element]) -> FiniteAlgebra:
        """Return the induced subalgebra on a closed, non-empty subset."""
        carrier = self._ordered_subset(subset)
        return FiniteAlgebra(carrier, self.operations)

    def enumerate_subalgebras(self) -> tuple[frozenset[Element], ...]:
        """Enumerate all non-empty subalgebras by exhaustive subset search."""
        count = len(self.carrier)
        results: list[frozenset[Element]] = []
        for mask in range(1, 1 << count):
            subset = frozenset(self.carrier[index] for index in range(count) if mask & (1 << index))
            if self.is_subalgebra(subset):
                results.append(subset)
        return tuple(results)

    @staticmethod
    def _partitions(elements: tuple[Element, ...]) -> Iterable[Partition]:
        """Yield each set partition once, with deterministic block ordering."""
        if not elements:
            yield ()
            return
        first = elements[0]
        for partition in FiniteAlgebra._partitions(elements[1:]):
            yield (frozenset((first,)), *partition)
            for index, block in enumerate(partition):
                merged = block | frozenset((first,))
                yield (*partition[:index], merged, *partition[index + 1 :])

    def _ordered_subset(self, subset: Iterable[Element] | None) -> tuple[Element, ...]:
        if subset is None:
            return self.carrier
        try:
            selected = frozenset(subset)
        except TypeError as exc:
            raise TypeError("Subalgebra elements must be hashable") from exc
        if not selected.issubset(set(self.carrier)):
            raise ValueError("Subset contains an element outside the carrier")
        ordered = tuple(element for element in self.carrier if element in selected)
        if not self.is_subalgebra(ordered):
            raise ValueError("Congruences can only be enumerated on a subalgebra")
        return ordered

    def is_congruence(
        self,
        partition: Iterable[Iterable[Element]],
        subset: Iterable[Element] | None = None,
    ) -> bool:
        """Check that a partition is compatible with every operation."""
        carrier = self._ordered_subset(subset)
        try:
            blocks = tuple(frozenset(block) for block in partition)
        except TypeError:
            return False
        if any(not block for block in blocks):
            return False
        flattened = [element for block in blocks for element in block]
        if len(flattened) != len(set(flattened)) or set(flattened) != set(carrier):
            return False
        if not blocks:
            return False
        block_of = {element: block for block in blocks for element in block}
        ordered_blocks = tuple(
            tuple(element for element in carrier if element in block) for block in blocks
        )

        for operation in self.operations:
            for argument_blocks in product(ordered_blocks, repeat=operation.arity):
                output_block: Block | None = None
                for arguments in product(*argument_blocks):
                    result = operation.apply(tuple(arguments))
                    result_class = block_of.get(result)
                    if result_class is None:
                        return False
                    if output_block is None:
                        output_block = result_class
                    elif result_class != output_block:
                        return False
        return True

    def enumerate_congruences(
        self,
        subset: Iterable[Element] | None = None,
        *,
        max_partitions: int | None = 250_000,
    ) -> tuple[Partition, ...]:
        """Enumerate congruences after guarding the Bell-number search space.

        The guard is checked before generating any partition. Set
        ``max_partitions=None`` only when the caller explicitly accepts the
        exhaustive Bell-number cost.
        """
        carrier = self._ordered_subset(subset)
        if max_partitions is not None and (
            not isinstance(max_partitions, int)
            or isinstance(max_partitions, bool)
            or max_partitions < 1
        ):
            raise ValueError("max_partitions must be a positive integer or None")
        candidates = bell_number(len(carrier))
        if max_partitions is not None and candidates > max_partitions:
            raise ValueError(
                f"Congruence enumeration requires {candidates} set partitions; "
                f"limit is {max_partitions}"
            )
        return tuple(
            partition
            for partition in self._partitions(carrier)
            if self.is_congruence(partition, carrier)
        )

    def quotient(self, congruence: Iterable[Iterable[Element]]) -> QuotientResult:
        """Construct the quotient after validating the supplied congruence."""
        blocks = tuple(frozenset(block) for block in congruence)
        if not self.is_congruence(blocks):
            raise ValueError("The supplied partition is not a congruence of this algebra")
        block_of = {element: block for block in blocks for element in block}
        order_index = {element: index for index, element in enumerate(self.carrier)}
        ordered_blocks = tuple(
            sorted(blocks, key=lambda block: min(order_index[value] for value in block))
        )

        quotient_operations: list[FiniteOperation] = []
        for operation in self.operations:

            def evaluator(
                arguments: tuple[Element, ...],
                *,
                operation: FiniteOperation = operation,
            ) -> Block:
                representatives = tuple(next(iter(block)) for block in arguments)
                result = operation.apply(representatives)
                return block_of[result]

            quotient_operations.append(FiniteOperation(operation.name, operation.arity, evaluator))

        quotient_algebra = FiniteAlgebra(ordered_blocks, tuple(quotient_operations))
        projection = tuple((element, block_of[element]) for element in self.carrier)
        return QuotientResult(quotient_algebra, ordered_blocks, projection)

    def canonical_signature(self) -> tuple[object, ...]:
        """Return an exact isomorphism-invariant operation-table signature.

        Canonical labeling is factorial in carrier size and intended for small
        finite structures. Named constants are fixed to reduce permutations.
        """
        size = len(self.carrier)
        ordered_operations = tuple(
            sorted(self.operations, key=lambda item: (item.name, item.arity))
        )
        operation_codes = tuple(
            (operation.name, operation.arity) for operation in ordered_operations
        )
        fixed_values: list[Element] = []
        for operation in ordered_operations:
            if operation.arity == 0:
                value = operation.apply(())
                if value not in fixed_values:
                    fixed_values.append(value)
        remaining = tuple(value for value in self.carrier if value not in fixed_values)

        best: tuple[object, ...] | None = None
        for suffix in permutations(remaining):
            ordering = (*fixed_values, *suffix)
            index_of = {element: index for index, element in enumerate(ordering)}
            tables = tuple(
                (
                    operation.name,
                    operation.arity,
                    tuple(
                        index_of[operation.apply(tuple(ordering[index] for index in args))]
                        for args in product(range(size), repeat=operation.arity)
                    ),
                )
                for operation in ordered_operations
            )
            candidate: tuple[object, ...] = (size, operation_codes, tables)
            if best is None or candidate < best:
                best = candidate
        if best is None:
            raise AssertionError("A finite algebra must have at least one carrier ordering")
        return best

    def enumerate_homomorphic_images(
        self,
        subset: Iterable[Element] | None = None,
        *,
        max_partitions: int | None = 250_000,
    ) -> tuple[HomomorphicImage, ...]:
        """Enumerate quotient images up to isomorphism, retaining all kernels."""
        structure = self if subset is None else self.subalgebra(subset)
        images: dict[tuple[object, ...], tuple[FiniteAlgebra, list[Partition]]] = {}
        for congruence in structure.enumerate_congruences(max_partitions=max_partitions):
            quotient = structure.quotient(congruence)
            key = quotient.algebra.canonical_signature()
            if key not in images:
                images[key] = (quotient.algebra, [])
            images[key][1].append(quotient.congruence)
        return tuple(
            HomomorphicImage(algebra, tuple(kernels)) for algebra, kernels in images.values()
        )


def _operation_signature(algebra: FiniteAlgebra) -> dict[str, int]:
    return {operation.name: operation.arity for operation in algebra.operations}


def validate_homomorphism(
    source: FiniteAlgebra,
    target: FiniteAlgebra,
    mapping: Mapping[Element, Element],
) -> bool:
    """Validate a total homomorphism for every operation, including constants.

    Raises ``TypeError`` for malformed API arguments and ``ValueError`` when
    the mapping is incomplete, leaves the target carrier, has a mismatched
    signature, or fails to preserve an operation. Returns ``True`` on success.
    """
    if not isinstance(source, FiniteAlgebra) or not isinstance(target, FiniteAlgebra):
        raise TypeError("Homomorphism source and target must be FiniteAlgebra instances")
    if not isinstance(mapping, Mapping):
        raise TypeError("A homomorphism must be supplied as a mapping")
    if set(mapping) != set(source.carrier):
        raise ValueError("A homomorphism must map every source element exactly once")
    if _operation_signature(source) != _operation_signature(target):
        raise ValueError("Source and target operation signatures do not match")

    target_carrier = set(target.carrier)
    images = tuple(mapping[value] for value in source.carrier)
    try:
        if any(value not in target_carrier for value in images):
            raise ValueError("A homomorphism image lies outside the target carrier")
    except TypeError as exc:
        raise ValueError("A homomorphism image must be a hashable target element") from exc

    target_operations = {operation.name: operation for operation in target.operations}
    for operation in source.operations:
        target_operation = target_operations[operation.name]
        for arguments in product(source.carrier, repeat=operation.arity):
            source_result = operation.apply(arguments)
            target_arguments = tuple(mapping[value] for value in arguments)
            target_result = target_operation.apply(target_arguments)
            if mapping[source_result] != target_result:
                raise ValueError(
                    f"Mapping does not preserve operation {operation.name!r} "
                    f"on arguments {arguments!r}"
                )
    return True


def validate_embedding(
    source: FiniteAlgebra,
    target: FiniteAlgebra,
    mapping: Mapping[Element, Element],
) -> bool:
    """Validate an injective homomorphism for the complete finite signature."""
    validate_homomorphism(source, target, mapping)
    images = tuple(mapping[value] for value in source.carrier)
    if len(set(images)) != len(images):
        raise ValueError("An embedding must be injective")
    return True


def validate_automorphism(
    algebra: FiniteAlgebra,
    mapping: Mapping[Element, Element],
) -> bool:
    """Validate a bijective endomorphism of a finite algebra."""
    validate_embedding(algebra, algebra, mapping)
    if set(mapping.values()) != set(algebra.carrier):
        raise ValueError("An automorphism must be surjective on the complete carrier")
    return True
