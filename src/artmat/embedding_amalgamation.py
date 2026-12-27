"""Finite automorphism, embedding and amalgamation witnesses for B_n.

The constructions implement the finite parts of Propositions 3.12, 3.13
and Proposition 3.20 from Carai, Kurtzhals and Moraschini (2026).
They are exact for the supplied finite model and do not claim class-level
Beth-companion or amalgamation theorems.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from itertools import product

from .expanded_algebras import ExpandedHeytingAlgebra
from .finite_universal_algebra import Element, FiniteAlgebra, FiniteOperation
from .heyting import TOP, HeytingElement


@dataclass(frozen=True, slots=True)
class AutomorphismWitness:
    """An expanded-algebra automorphism induced by an atom permutation."""

    atom_permutation: tuple[tuple[Element, Element], ...]
    element_mapping: tuple[tuple[HeytingElement, HeytingElement], ...]
    fixed_elements: tuple[HeytingElement, ...] = ()
    moved_element: HeytingElement | None = None

    @property
    def is_automorphism(self) -> bool:
        domain = {left for left, _right in self.element_mapping}
        image = {right for _left, right in self.element_mapping}
        return (
            len(domain) == len(self.element_mapping)
            and len(image) == len(self.element_mapping)
            and domain == image
        )

    def image(self, value: HeytingElement) -> HeytingElement:
        mapping = dict(self.element_mapping)
        try:
            return mapping[value]
        except KeyError as exc:
            raise ValueError("The value is outside the automorphism domain") from exc


@dataclass(frozen=True, slots=True)
class EmbeddingConjugacyWitness:
    """Automorphism i with first_embedding = i composed with second_embedding."""

    source_carrier: tuple[Element, ...]
    first_embedding: tuple[tuple[Element, HeytingElement], ...]
    second_embedding: tuple[tuple[Element, HeytingElement], ...]
    automorphism: AutomorphismWitness

    @property
    def commutes(self) -> bool:
        first = dict(self.first_embedding)
        second = dict(self.second_embedding)
        return all(
            self.automorphism.image(second[value]) == first[value] for value in self.source_carrier
        )


@dataclass(frozen=True, slots=True)
class TrivialAmalgamationWitness:
    """The unique one-element amalgam for the trivial branch of Proposition 3.20."""

    source_carrier: tuple[Element, ...]
    left_carrier: tuple[Element, ...]
    right_carrier: tuple[Element, ...]
    target_algebra: FiniteAlgebra
    left_embedding: tuple[tuple[Element, Element], ...]
    right_embedding: tuple[tuple[Element, Element], ...]
    left_leg: tuple[tuple[Element, Element], ...]
    right_leg: tuple[tuple[Element, Element], ...]

    @property
    def commutes(self) -> bool:
        left_embedding = dict(self.left_embedding)
        right_embedding = dict(self.right_embedding)
        left_leg = dict(self.left_leg)
        right_leg = dict(self.right_leg)
        return all(
            left_leg[left_embedding[value]] == right_leg[right_embedding[value]]
            for value in self.source_carrier
        )


@dataclass(frozen=True, slots=True)
class _TrivialElement:
    """Distinct carrier marker for a generated one-element algebra."""

    role: str


@dataclass(frozen=True, slots=True)
class FiniteAmalgamationWitness:
    """A commuting finite amalgam with target B_n."""

    source_carrier: tuple[Element, ...]
    left_subalgebra: tuple[HeytingElement, ...]
    right_subalgebra: tuple[HeytingElement, ...]
    left_embedding: tuple[tuple[Element, HeytingElement], ...]
    right_embedding: tuple[tuple[Element, HeytingElement], ...]
    left_leg: tuple[tuple[HeytingElement, HeytingElement], ...]
    right_leg: tuple[tuple[HeytingElement, HeytingElement], ...]
    target_carrier: tuple[HeytingElement, ...]
    conjugating_automorphism: AutomorphismWitness

    @property
    def commutes(self) -> bool:
        left_embedding = dict(self.left_embedding)
        right_embedding = dict(self.right_embedding)
        left_leg = dict(self.left_leg)
        right_leg = dict(self.right_leg)
        return all(
            left_leg[left_embedding[value]] == right_leg[right_embedding[value]]
            for value in self.source_carrier
        )


def _signature(algebra: FiniteAlgebra) -> dict[str, int]:
    return {operation.name: operation.arity for operation in algebra.operations}


def _validate_embedding(
    source: FiniteAlgebra,
    target: FiniteAlgebra,
    mapping: Mapping[Element, Element],
) -> None:
    """Validate a total injective homomorphism for the complete signature."""
    if not isinstance(source, FiniteAlgebra) or not isinstance(target, FiniteAlgebra):
        raise TypeError("Embedding source and target must be FiniteAlgebra instances")
    if not isinstance(mapping, Mapping):
        raise TypeError("An embedding must be supplied as a mapping")
    if set(mapping) != set(source.carrier):
        raise ValueError("An embedding must map every source element exactly once")
    images = tuple(mapping[value] for value in source.carrier)
    if len(set(images)) != len(images):
        raise ValueError("An embedding must be injective")
    if any(value not in target.carrier for value in images):
        raise ValueError("An embedding image lies outside the target carrier")
    if _signature(source) != _signature(target):
        raise ValueError("Source and target operation signatures do not match")

    for operation in source.operations:
        target_operation = target.operation(operation.name)
        if operation.arity == 0:
            source_value = operation.apply(())
            target_value = target_operation.apply(())
            if mapping[source_value] != target_value:
                raise ValueError(f"Embedding does not preserve constant {operation.name!r}")
            continue

        for arguments in product(source.carrier, repeat=operation.arity):
            source_output = operation.apply(arguments)
            target_arguments = tuple(mapping[value] for value in arguments)
            target_output = target_operation.apply(target_arguments)
            if mapping[source_output] != target_output:
                raise ValueError(f"Embedding does not preserve operation {operation.name!r}")


def _validate_automorphism(
    expanded: ExpandedHeytingAlgebra,
    mapping: Mapping[HeytingElement, HeytingElement],
) -> None:
    carrier = expanded.carrier
    if set(mapping) != set(carrier) or set(mapping.values()) != set(carrier):
        raise ValueError("An automorphism must be a bijection of the complete B_n carrier")
    _validate_embedding(expanded.structure, expanded.structure, mapping)


def _atoms_of_algebra(algebra: FiniteAlgebra) -> tuple[Element, ...]:
    """Return atoms of the bounded-lattice reduct of a finite source algebra."""
    zero = algebra.apply("zero")
    atoms: list[Element] = []
    for value in algebra.carrier:
        if value == zero:
            continue
        if not any(
            candidate != zero
            and candidate != value
            and algebra.apply("meet", candidate, value) == candidate
            for candidate in algebra.carrier
        ):
            atoms.append(value)
    return tuple(atoms)


def _support_blocks(
    expanded: ExpandedHeytingAlgebra,
    source: FiniteAlgebra,
    embedding: Mapping[Element, HeytingElement],
) -> tuple[frozenset[HeytingElement], ...]:
    """Atom supports of embedded source atoms, in source-carrier order."""
    source_atoms = _atoms_of_algebra(source)
    if not source_atoms:
        raise ValueError("A nontrivial bounded-lattice source must have an atom")

    all_atoms = frozenset(frozenset((atom,)) for atom in expanded.reduct.atoms)
    supports = tuple(expanded.reduct.atoms_below(embedding[atom]) for atom in source_atoms)

    for support in supports:
        if not support:
            raise ValueError("An embedded source atom has empty target atom support")

    for index, support in enumerate(supports):
        if any(
            not support.isdisjoint(other)
            for other_index, other in enumerate(supports)
            if index != other_index
        ):
            raise ValueError("Distinct source atoms have overlapping target atom supports")

    if frozenset().union(*supports) != all_atoms:
        raise ValueError("The images of the source atoms do not cover the target atom set")
    return supports


def build_atom_permutation_automorphism(
    expanded: ExpandedHeytingAlgebra,
    permutation: Mapping[Element, Element],
) -> AutomorphismWitness:
    """Build and exhaustively validate the automorphism from Proposition 3.12."""
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    if not isinstance(permutation, Mapping):
        raise TypeError("permutation must be a mapping of atom labels")
    labels = expanded.reduct.atoms
    if set(permutation) != set(labels) or set(permutation.values()) != set(labels):
        raise ValueError("Mapping must be a permutation of the complete atom set")

    element_mapping = expanded.reduct.automorphism(dict(permutation))
    _validate_automorphism(expanded, element_mapping)
    return AutomorphismWitness(
        atom_permutation=tuple((atom, permutation[atom]) for atom in labels),
        element_mapping=tuple((value, element_mapping[value]) for value in expanded.carrier),
    )


def build_pointwise_stabilizer_automorphism(
    expanded: ExpandedHeytingAlgebra,
    subalgebra: Iterable[HeytingElement],
    moved_element: HeytingElement,
) -> AutomorphismWitness:
    """Implement Proposition 3.13(i) for a concrete C <= B_n.

    Returns an automorphism fixing every element of C while moving the
    selected b in B_n minus (C union {e}). It uses a transposition of two
    target atoms inside one support block belonging to an atom of C.
    """
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    try:
        selected = frozenset(subalgebra)
    except TypeError as exc:
        raise TypeError("Subalgebra elements must be hashable") from exc
    if not expanded.structure.is_subalgebra(selected):
        raise ValueError("The supplied carrier is not a subalgebra of B_n")
    if moved_element not in expanded.carrier:
        raise ValueError("The selected element is outside B_n")
    if moved_element in selected:
        raise ValueError("The selected element must be outside the subalgebra")
    if moved_element == expanded.reduct.e:
        raise ValueError("The second-largest element e is excluded by Proposition 3.13(i)")

    reduct = expanded.reduct
    zero = reduct.bottom
    subalgebra_atoms = tuple(
        value
        for value in selected
        if value != zero
        and not any(
            candidate != zero and candidate != value and reduct.leq(candidate, value)
            for candidate in selected
        )
    )
    if not subalgebra_atoms:
        raise AssertionError("A bounded nontrivial subalgebra must have an atom")

    target_atoms = tuple(frozenset((atom,)) for atom in reduct.atoms)
    blocks = tuple(
        frozenset(atom for atom in target_atoms if reduct.leq(atom, source_atom))
        for source_atom in subalgebra_atoms
    )
    if frozenset().union(*blocks) != frozenset(target_atoms):
        raise AssertionError("The atom supports of subalgebra atoms do not cover B_n atoms")
    for index, block in enumerate(blocks):
        if any(
            not block.isdisjoint(other)
            for other_index, other in enumerate(blocks)
            if index != other_index
        ):
            raise AssertionError("Distinct subalgebra atoms have overlapping supports")

    below = reduct.atoms_below(moved_element)
    transposition: tuple[HeytingElement, HeytingElement] | None = None
    for block in blocks:
        inside = tuple(atom for atom in target_atoms if atom in block and atom in below)
        outside = tuple(atom for atom in target_atoms if atom in block and atom not in below)
        if inside and outside:
            transposition = (inside[0], outside[0])
            break
    if transposition is None:
        raise AssertionError(
            "No partially intersected atom-support block was found; "
            "the finite Proposition 3.13(i) construction failed"
        )

    left_atom, right_atom = transposition
    left_label = next(iter(left_atom))
    right_label = next(iter(right_atom))
    permutation = {atom: atom for atom in reduct.atoms}
    permutation[left_label] = right_label
    permutation[right_label] = left_label

    base_witness = build_atom_permutation_automorphism(expanded, permutation)
    element_mapping = dict(base_witness.element_mapping)
    if any(element_mapping[value] != value for value in selected):
        raise AssertionError("The constructed automorphism does not fix the subalgebra pointwise")
    if element_mapping[moved_element] == moved_element:
        raise AssertionError("The constructed automorphism did not move the selected element")

    return AutomorphismWitness(
        atom_permutation=base_witness.atom_permutation,
        element_mapping=base_witness.element_mapping,
        fixed_elements=tuple(value for value in expanded.carrier if value in selected),
        moved_element=moved_element,
    )


def build_embedding_automorphism_witness(
    expanded: ExpandedHeytingAlgebra,
    source: FiniteAlgebra,
    first_embedding: Mapping[Element, HeytingElement],
    second_embedding: Mapping[Element, HeytingElement],
) -> EmbeddingConjugacyWitness:
    """Implement Proposition 3.13(ii) for two embeddings into one concrete B_n.

    The output automorphism i satisfies first_embedding = i composed with
    second_embedding. Unary f_{k,n} operations encode atom-support cardinality;
    source atoms partition the target atoms, so the support blocks can be
    matched by a permutation and leftover atoms can be paired arbitrarily.
    """
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    _validate_embedding(source, expanded.structure, first_embedding)
    _validate_embedding(source, expanded.structure, second_embedding)

    first_supports = _support_blocks(expanded, source, first_embedding)
    second_supports = _support_blocks(expanded, source, second_embedding)
    if len(first_supports) != len(second_supports):
        raise AssertionError("The two embeddings have different source-atom counts")

    target_atoms = tuple(frozenset((atom,)) for atom in expanded.reduct.atoms)
    label_permutation: dict[Element, Element] = {}

    for source_atom, first_support, second_support in zip(
        _atoms_of_algebra(source),
        first_supports,
        second_supports,
        strict=True,
    ):
        first_image = first_embedding[source_atom]
        second_image = second_embedding[source_atom]
        if len(first_support) != len(second_support):
            raise ValueError(
                "The embeddings assign different atom-support sizes to one source atom"
            )
        if (first_image is TOP) != (second_image is TOP):
            raise ValueError("The embeddings disagree on the top boundary atom")
        if (first_image == expanded.reduct.e) != (second_image == expanded.reduct.e):
            raise ValueError("The embeddings disagree on the second-largest boundary element")

        for k in range(1, expanded.n):
            expected_first = expanded.apply_implicit(k, first_image)
            expected_second = expanded.apply_implicit(k, second_image)
            expected_by_size = (
                TOP
                if len(first_support) == expanded.n or len(first_support) <= k
                else expanded.reduct.e
            )
            if expected_first != expected_by_size or expected_second != expected_by_size:
                raise AssertionError(
                    "The unary threshold operations do not encode the support size"
                )

        first_order = tuple(atom for atom in target_atoms if atom in first_support)
        second_order = tuple(atom for atom in target_atoms if atom in second_support)
        for first_atom, second_atom in zip(first_order, second_order, strict=True):
            first_label = next(iter(first_atom))
            second_label = next(iter(second_atom))
            label_permutation[second_label] = first_label

    remaining_first = tuple(
        atom for atom in expanded.reduct.atoms if atom not in set(label_permutation.values())
    )
    remaining_second = tuple(
        atom for atom in expanded.reduct.atoms if atom not in set(label_permutation)
    )
    if len(remaining_first) != len(remaining_second):
        raise AssertionError("Unassigned target atoms cannot be paired bijectively")
    for first_atom, second_atom in zip(remaining_first, remaining_second, strict=True):
        label_permutation[second_atom] = first_atom

    automorphism = build_atom_permutation_automorphism(expanded, label_permutation)
    element_mapping = dict(automorphism.element_mapping)
    if any(
        element_mapping[second_embedding[value]] != first_embedding[value]
        for value in source.carrier
    ):
        raise AssertionError(
            "The constructed atom permutation does not conjugate the two embeddings"
        )

    return EmbeddingConjugacyWitness(
        source_carrier=source.carrier,
        first_embedding=tuple((value, first_embedding[value]) for value in source.carrier),
        second_embedding=tuple((value, second_embedding[value]) for value in source.carrier),
        automorphism=automorphism,
    )


def build_finite_amalgamation_witness(
    expanded: ExpandedHeytingAlgebra,
    source: FiniteAlgebra,
    left_subalgebra: Iterable[HeytingElement],
    right_subalgebra: Iterable[HeytingElement],
    left_embedding: Mapping[Element, HeytingElement],
    right_embedding: Mapping[Element, HeytingElement],
) -> FiniteAmalgamationWitness:
    """Build a commuting amalgam in B_n for two subalgebra embeddings.

    The left and right targets must be concrete subalgebras of B_n. The
    result uses the inclusion of the left target and the composition of the
    right inclusion with the automorphism supplied by Proposition 3.13(ii).
    This is the finite nontrivial branch of the amalgamation construction
    used in Proposition 3.20.
    """
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    try:
        left_set = frozenset(left_subalgebra)
        right_set = frozenset(right_subalgebra)
    except TypeError as exc:
        raise TypeError("Amalgam subalgebra carriers must be hashable") from exc
    if not expanded.structure.is_subalgebra(left_set):
        raise ValueError("The left carrier is not a subalgebra of B_n")
    if not expanded.structure.is_subalgebra(right_set):
        raise ValueError("The right carrier is not a subalgebra of B_n")

    left_structure = expanded.structure.subalgebra(left_set)
    right_structure = expanded.structure.subalgebra(right_set)
    _validate_embedding(source, left_structure, left_embedding)
    _validate_embedding(source, right_structure, right_embedding)

    left_into_target = {value: left_embedding[value] for value in source.carrier}
    right_into_target = {value: right_embedding[value] for value in source.carrier}
    conjugacy = build_embedding_automorphism_witness(
        expanded,
        source,
        left_into_target,
        right_into_target,
    )
    automorphism_map = dict(conjugacy.automorphism.element_mapping)

    left_leg = {value: value for value in left_structure.carrier}
    right_leg = {value: automorphism_map[value] for value in right_structure.carrier}
    _validate_embedding(left_structure, expanded.structure, left_leg)
    _validate_embedding(right_structure, expanded.structure, right_leg)

    if any(
        left_leg[left_embedding[value]] != right_leg[right_embedding[value]]
        for value in source.carrier
    ):
        raise AssertionError("The proposed amalgamation diagram does not commute")

    witness = FiniteAmalgamationWitness(
        source_carrier=source.carrier,
        left_subalgebra=left_structure.carrier,
        right_subalgebra=right_structure.carrier,
        left_embedding=tuple((value, left_embedding[value]) for value in source.carrier),
        right_embedding=tuple((value, right_embedding[value]) for value in source.carrier),
        left_leg=tuple((value, left_leg[value]) for value in left_structure.carrier),
        right_leg=tuple((value, right_leg[value]) for value in right_structure.carrier),
        target_carrier=expanded.carrier,
        conjugating_automorphism=conjugacy.automorphism,
    )
    if not witness.commutes:
        raise AssertionError("The amalgamation witness failed its commuting-square check")
    return witness


def build_trivial_amalgamation_witness(
    expanded: ExpandedHeytingAlgebra,
    source: FiniteAlgebra,
    left_algebra: FiniteAlgebra,
    right_algebra: FiniteAlgebra,
    left_embedding: Mapping[Element, Element],
    right_embedding: Mapping[Element, Element],
) -> TrivialAmalgamationWitness:
    """Construct the one-element amalgam when source and both targets are trivial.

    This is the separate trivial branch of Proposition 3.20. All four
    algebras use the complete L_{F_n} signature; every operation on a
    one-element carrier necessarily returns its unique element.
    """
    if not isinstance(expanded, ExpandedHeytingAlgebra):
        raise TypeError("expanded must be an ExpandedHeytingAlgebra")
    algebras = (source, left_algebra, right_algebra)
    if any(not isinstance(algebra, FiniteAlgebra) for algebra in algebras):
        raise TypeError("Trivial amalgamation inputs must be FiniteAlgebra instances")
    if any(len(algebra.carrier) != 1 for algebra in algebras):
        raise ValueError("The trivial amalgamation branch requires three one-element algebras")

    expected_signature = _signature(expanded.structure)
    if any(_signature(algebra) != expected_signature for algebra in algebras):
        raise ValueError("All trivial algebras must use the complete L_{F_n} signature")

    _validate_embedding(source, left_algebra, left_embedding)
    _validate_embedding(source, right_algebra, right_embedding)

    target_value = _TrivialElement("amalgam")
    target_operations = tuple(
        FiniteOperation(
            operation.name,
            operation.arity,
            lambda _arguments, result=target_value: result,
        )
        for operation in expanded.operations
    )
    target = FiniteAlgebra((target_value,), target_operations)

    left_leg = {left_algebra.carrier[0]: target_value}
    right_leg = {right_algebra.carrier[0]: target_value}
    _validate_embedding(left_algebra, target, left_leg)
    _validate_embedding(right_algebra, target, right_leg)

    witness = TrivialAmalgamationWitness(
        source_carrier=source.carrier,
        left_carrier=left_algebra.carrier,
        right_carrier=right_algebra.carrier,
        target_algebra=target,
        left_embedding=tuple((value, left_embedding[value]) for value in source.carrier),
        right_embedding=tuple((value, right_embedding[value]) for value in source.carrier),
        left_leg=tuple((value, left_leg[value]) for value in left_algebra.carrier),
        right_leg=tuple((value, right_leg[value]) for value in right_algebra.carrier),
    )
    if not witness.commutes:
        raise AssertionError("The trivial amalgamation square does not commute")
    return witness
