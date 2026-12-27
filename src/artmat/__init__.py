"""Art-Mat-Engine: finite algebra research primitives."""

from .congruence_properties import (
    CongruenceExtensionWitness,
    CongruencePreservationReport,
    enumerate_heyting_congruences,
    validate_finite_congruence_properties,
)
from .expanded_algebras import (
    ExpandedHeytingAlgebra,
    LanguageLFN,
    OperationSymbol,
    build_b_n,
    language_l_fn,
)
from .finite_universal_algebra import (
    FiniteAlgebra,
    FiniteOperation,
    HomomorphicImage,
    QuotientResult,
)
from .heyting import TOP, FiniteHeytingAlgebra, HeytingElement
from .implicit_operations import implicit_operation_f_kn
from .pp_formulas import (
    PhiWitness,
    PsiWitness,
    build_phi_witness,
    d_term,
    enumerate_psi_outputs_exhaustive,
    evaluate_psi,
    phi_formula_outputs,
    psi_possible_outputs,
    validate_phi_characterization,
    validate_phi_witness,
)
from .section2_counterexample import Section2Counterexample
from .section2_quotient_obstruction import (
    Section2QuotientObstruction,
    build_section2_quotient_obstruction,
)

__all__ = [
    "TOP",
    "CongruenceExtensionWitness",
    "CongruencePreservationReport",
    "ExpandedHeytingAlgebra",
    "FiniteAlgebra",
    "FiniteHeytingAlgebra",
    "FiniteOperation",
    "HeytingElement",
    "HomomorphicImage",
    "LanguageLFN",
    "OperationSymbol",
    "PhiWitness",
    "PsiWitness",
    "QuotientResult",
    "Section2Counterexample",
    "Section2QuotientObstruction",
    "build_b_n",
    "build_phi_witness",
    "build_section2_quotient_obstruction",
    "d_term",
    "enumerate_heyting_congruences",
    "enumerate_psi_outputs_exhaustive",
    "evaluate_psi",
    "implicit_operation_f_kn",
    "language_l_fn",
    "phi_formula_outputs",
    "psi_possible_outputs",
    "validate_finite_congruence_properties",
    "validate_phi_characterization",
    "validate_phi_witness",
]
