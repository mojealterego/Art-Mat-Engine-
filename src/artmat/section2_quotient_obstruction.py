"""Executable finite certificate for the Section 2 quotient obstruction.

This module checks the concrete algebraic premises used in the paper's
contradiction argument. The use of pp-formula preservation under subalgebras
is a mathematical inference rule, not a finite-model theorem proved here.
"""
from __future__ import annotations

from dataclasses import dataclass

from .finite_universal_algebra import Block, FiniteAlgebra, FiniteOperation, QuotientResult
from .section2_counterexample import (
    A1,
    A2,
    A3,
    A5,
    A6,
    ELEMENTS,
    ONE,
    SUBALGEBRA_WITHOUT_A4,
    ZERO,
    Section2Counterexample,
)


def pp_outputs(algebra: FiniteAlgebra, value: Block) -> frozenset[Block]:
    """Evaluate exists z (x + y = Diamond(z)) in a finite algebra."""
    if value not in algebra.carrier:
        raise ValueError("The input is outside the algebra carrier")
    return frozenset(
        y
        for y in algebra.carrier
        if any(
            algebra.apply("plus", value, y) == algebra.apply("diamond", witness)
            for witness in algebra.carrier
        )
    )


@dataclass(frozen=True, slots=True)
class Section2QuotientObstruction:
    """Finite witness that quotient pp-value and inherited operation disagree."""

    quotient_result: QuotientResult
    zero_class: Block
    top_class: Block
    diamond_witness_class: Block
    pp_defined_output: Block
    inherited_operation_output: Block
    pp_outputs_at_zero: frozenset[Block]
    pp_outputs_by_input: tuple[tuple[Block, Block], ...]

    def validate(self) -> None:
        """Validate all finite premises and the contradictory required values."""
        if self.zero_class == self.top_class:
            raise AssertionError("The quotient collapsed its bounded endpoints")
        if self.diamond_witness_class != self.top_class:
            raise AssertionError("The claimed pp witness does not represent top")
        witness_left = self.quotient_result.algebra.apply(
            "plus", self.zero_class, self.top_class
        )
        witness_right = self.quotient_result.algebra.apply(
            "diamond", self.diamond_witness_class
        )
        if witness_left != witness_right or witness_left != self.pp_defined_output:
            raise AssertionError("The stored existential witness does not satisfy phi")
        if self.pp_outputs_at_zero != frozenset({self.pp_defined_output}):
            raise AssertionError("The pp formula is not single-valued at quotient zero")
        if self.pp_defined_output != self.top_class:
            raise AssertionError("The quotient pp formula does not return the top class")
        if self.inherited_operation_output == self.pp_defined_output:
            raise AssertionError(
                "The pp-defined and inherited operations unexpectedly agree"
            )
        if len(self.pp_outputs_by_input) != len(self.quotient_result.algebra.carrier):
            raise AssertionError("The pp formula is not total on the quotient")
        for value, expected in self.pp_outputs_by_input:
            actual = pp_outputs(self.quotient_result.algebra, value)
            if actual != frozenset({expected}):
                raise AssertionError(
                    "The pp formula is not uniquely defined on the quotient"
                )
        if self.quotient_result.algebra.apply(
            "implicit_f", self.zero_class
        ) != self.inherited_operation_output:
            raise AssertionError("The quotient operation is not induced as expected")


def build_section2_quotient_obstruction(
    model: Section2Counterexample | None = None,
) -> Section2QuotientObstruction:
    """Build and validate the paper's C/theta obstruction from operation tables."""
    algebra_model = model or Section2Counterexample()
    reduct = algebra_model.as_finite_algebra()
    expanded = FiniteAlgebra(
        carrier=ELEMENTS,
        operations=(
            *reduct.operations,
            FiniteOperation(
                "implicit_f",
                1,
                lambda arguments: algebra_model.implicit_operation(arguments[0]),
            ),
        ),
    )
    subalgebra = expanded.subalgebra(SUBALGEBRA_WITHOUT_A4)

    theta = (
        frozenset((ZERO,)),
        frozenset((A1,)),
        frozenset((A2,)),
        frozenset((A3,)),
        frozenset((A5,)),
        frozenset((A6, ONE)),
    )
    if not subalgebra.is_congruence(theta):
        raise AssertionError("Theta is not a congruence of the expanded subalgebra")

    quotient = subalgebra.quotient(theta)
    zero_class = quotient.project(ZERO)
    top_class = quotient.project(ONE)
    witness_class = quotient.project(ONE)
    outputs = pp_outputs(quotient.algebra, zero_class)
    if len(outputs) != 1:
        raise AssertionError("The pp formula is not unique at quotient zero")
    pp_output = next(iter(outputs))
    inherited = quotient.algebra.apply("implicit_f", zero_class)

    all_outputs: list[tuple[Block, Block]] = []
    for value in quotient.algebra.carrier:
        values = pp_outputs(quotient.algebra, value)
        if len(values) != 1:
            raise AssertionError("The pp formula is not total and unique on the quotient")
        all_outputs.append((value, next(iter(values))))

    certificate = Section2QuotientObstruction(
        quotient_result=quotient,
        zero_class=zero_class,
        top_class=top_class,
        diamond_witness_class=witness_class,
        pp_defined_output=pp_output,
        inherited_operation_output=inherited,
        pp_outputs_at_zero=outputs,
        pp_outputs_by_input=tuple(all_outputs),
    )
    certificate.validate()
    return certificate
