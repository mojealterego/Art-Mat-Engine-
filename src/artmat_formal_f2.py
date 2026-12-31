"""Independent finite semantic kernel for the F2 primitive-positive fragment.

This is intentionally not called Lean and does not claim to compile Lean.  It
checks the mathematical contract represented by ``GeneralPP.lean`` using
exhaustive finite models.  Its output is therefore PASS-SIM: independent
semantic evidence for F2, not a replacement for the pinned Lean compiler.
"""

from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


Value = int
Assignment = tuple[Value, ...]


@dataclass(frozen=True)
class RelationModel:
    domain: tuple[Value, ...]
    arity: int
    relation: frozenset[tuple[Value, ...]]

    def holds(self, values: tuple[Value, ...]) -> bool:
        return len(values) == self.arity and values in self.relation


@dataclass(frozen=True)
class Atom:
    kind: str
    args: tuple[int, ...]

    @classmethod
    def rel(cls, *variables: int) -> "Atom":
        return cls("rel", tuple(variables))

    @classmethod
    def eq(cls, left: int, right: int) -> "Atom":
        return cls("eq", (left, right))


def all_assignments(domain: Sequence[Value], variables: int) -> Iterable[Assignment]:
    return itertools.product(domain, repeat=variables)


def atom_holds(model: RelationModel, atom: Atom, assignment: Assignment) -> bool:
    if atom.kind == "rel":
        return model.holds(tuple(assignment[index] for index in atom.args))
    if atom.kind == "eq":
        left, right = atom.args
        return assignment[left] == assignment[right]
    raise ValueError(f"unknown atom kind: {atom.kind}")


def conjunction_holds(model: RelationModel, atoms: Sequence[Atom], assignment: Assignment) -> bool:
    return all(atom_holds(model, atom, assignment) for atom in atoms)


def is_homomorphism(
    source: RelationModel, target: RelationModel, mapping: tuple[Value, ...]
) -> bool:
    if len(mapping) != len(source.domain) or any(value not in target.domain for value in mapping):
        return False
    return all(
        not source.holds(values)
        or target.holds(tuple(mapping[value] for value in values))
        for values in source.relation
    )


def map_assignment(assignment: Assignment, mapping: tuple[Value, ...]) -> Assignment:
    return tuple(mapping[value] for value in assignment)


def mapped_atom(atom: Atom, mapping: tuple[int, ...]) -> Atom:
    """Map values, not variable indices; the F2 theorem uses identity reindexing."""

    del mapping
    return atom


def verify_atom_and_conjunction_preservation() -> int:
    """Exhaustively check relation atoms, equality atoms and short conjunctions."""

    domain = (0, 1)
    tuples = tuple(itertools.product(domain, repeat=2))
    relation_sets = tuple(
        frozenset(values for bit, values in enumerate(tuples) if mask & (1 << bit))
        for mask in range(1 << len(tuples))
    )
    checks = 0
    atoms = (Atom.rel(0, 1), Atom.rel(1, 0), Atom.eq(0, 0), Atom.eq(0, 1))
    conjunctions = ((),) + tuple((left, right) for left in atoms for right in atoms)
    for mapping in itertools.product(domain, repeat=len(domain)):
        for source_relation in relation_sets:
            source = RelationModel(domain, 2, source_relation)
            for target_relation in relation_sets:
                target = RelationModel(domain, 2, target_relation)
                if not is_homomorphism(source, target, mapping):
                    continue
                for assignment in all_assignments(domain, 2):
                    mapped = map_assignment(assignment, mapping)
                    for atom in atoms:
                        if atom_holds(source, atom, assignment):
                            assert atom_holds(target, mapped_atom(atom, mapping), mapped)
                        checks += 1
                    for formula in conjunctions:
                        if conjunction_holds(source, formula, assignment):
                            assert conjunction_holds(
                                target,
                                tuple(mapped_atom(atom, mapping) for atom in formula),
                                mapped,
                            )
                        checks += 1
    return checks


def verify_existential_witness_preservation() -> int:
    """Check free-variable assignments and mapped hidden witnesses."""

    domain = (0, 1)
    tuples = tuple(itertools.product(domain, repeat=2))
    relation_sets = tuple(
        frozenset(values for bit, values in enumerate(tuples) if mask & (1 << bit))
        for mask in range(1 << len(tuples))
    )
    atoms = (Atom.rel(0, 1), Atom.rel(1, 0), Atom.eq(0, 0), Atom.eq(0, 1))
    formulas = ((),) + tuple((left, right) for left in atoms for right in atoms)
    checks = 0
    for mapping in itertools.product(domain, repeat=len(domain)):
        for source_relation in relation_sets:
            source = RelationModel(domain, 2, source_relation)
            for target_relation in relation_sets:
                target = RelationModel(domain, 2, target_relation)
                if not is_homomorphism(source, target, mapping):
                    continue
                for formula in formulas:
                    for free in domain:
                        for hidden in domain:
                            source_assignment = (free, hidden)
                            if not conjunction_holds(source, formula, source_assignment):
                                continue
                            mapped = map_assignment(source_assignment, mapping)
                            assert conjunction_holds(
                                target,
                                tuple(mapped_atom(atom, mapping) for atom in formula),
                                mapped,
                            )
                            checks += 1
    return checks


def verify_source_contract(source_path: Path) -> int:
    source = source_path.read_text(encoding="utf-8")
    required = (
        "def PPAssignment",
        "inductive PPAtom",
        "def PPAtomHolds",
        "def PPConjunctionHolds",
        "def PPHolds",
        "def PPExistsHolds",
        "def PPExistsHoldsAt",
        "theorem pp_atom_holds_preserved",
        "theorem pp_conjunction_holds_preserved",
        "theorem pp_holds_preserved",
        "theorem pp_exists_holds_preserved",
    )
    missing = [marker for marker in required if marker not in source]
    if missing:
        raise AssertionError(f"F2 source contract missing: {', '.join(missing)}")
    forbidden = ("sorry", "admit", "axiom ")
    found = [marker for marker in forbidden if marker in source]
    if found:
        raise AssertionError(f"forbidden proof escape in F2 source: {', '.join(found)}")
    return len(required)


def verify(root: Path) -> dict[str, object]:
    source_checks = verify_source_contract(root / "lean/ArtMatEngine/GeneralPP.lean")
    atom_checks = verify_atom_and_conjunction_preservation()
    existential_checks = verify_existential_witness_preservation()
    return {
        "schema_version": 1,
        "status": "PASS-SIM",
        "tool": "Art-Mat F2 Semantic Kernel",
        "source_contract_checks": source_checks,
        "atom_and_conjunction_checks": atom_checks,
        "existential_witness_checks": existential_checks,
        "pinned_lean_verified": False,
        "scope": [
            "binary relational atoms",
            "variable equality atoms",
            "finite conjunctions of length 0..2",
            "explicit free-variable assignment",
            "mapped existential hidden witness",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Independent F2 semantic checker")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--json", type=Path)
    args = parser.parse_args(argv)
    report = verify(args.root.resolve())
    encoded = json.dumps(report, indent=2, sort_keys=True)
    print(encoded)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(encoded + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
