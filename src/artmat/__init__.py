"""Art-Mat-Engine: finite algebra research primitives."""

from .finite_universal_algebra import (
    FiniteAlgebra,
    FiniteOperation,
    HomomorphicImage,
    QuotientResult,
)
from .heyting import FiniteHeytingAlgebra, HeytingElement, TOP
from .implicit_operations import implicit_operation_f_kn
from .section2_counterexample import Section2Counterexample

__all__ = [
    "FiniteAlgebra",
    "FiniteOperation",
    "HomomorphicImage",
    "QuotientResult",
    "FiniteHeytingAlgebra",
    "HeytingElement",
    "TOP",
    "implicit_operation_f_kn",
    "Section2Counterexample",
]
