"""Art-Mat-Engine: finite algebra research primitives."""

from .congruence_properties import (
    CongruenceExtensionWitness,
    CongruencePreservationReport,
    enumerate_heyting_congruences,
    validate_finite_congruence_properties,
)
from .embedding_amalgamation import (
    AutomorphismWitness,
    EmbeddingConjugacyWitness,
    FiniteAmalgamationWitness,
    TrivialAmalgamationWitness,
    build_atom_permutation_automorphism,
    build_embedding_automorphism_witness,
    build_finite_amalgamation_witness,
    build_pointwise_stabilizer_automorphism,
    build_trivial_amalgamation_witness,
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
from .simple_beth_companion import (
    AtomGeneratedSubalgebraWitness,
    NaturalityContradictionWitness,
    NoSimpleBethCompanionCertificate,
    ProofDependency,
    ProofStep,
    build_no_simple_beth_companion_certificate,
)

__all__ = [
    "TOP",
    "AtomGeneratedSubalgebraWitness",
    "AutomorphismWitness",
    "CongruenceExtensionWitness",
    "CongruencePreservationReport",
    "EmbeddingConjugacyWitness",
    "ExpandedHeytingAlgebra",
    "FiniteAlgebra",
    "FiniteAmalgamationWitness",
    "FiniteHeytingAlgebra",
    "FiniteOperation",
    "HeytingElement",
    "HomomorphicImage",
    "LanguageLFN",
    "NaturalityContradictionWitness",
    "NoSimpleBethCompanionCertificate",
    "OperationSymbol",
    "PhiWitness",
    "ProofDependency",
    "ProofStep",
    "PsiWitness",
    "QuotientResult",
    "Section2Counterexample",
    "Section2QuotientObstruction",
    "TrivialAmalgamationWitness",
    "build_atom_permutation_automorphism",
    "build_b_n",
    "build_embedding_automorphism_witness",
    "build_finite_amalgamation_witness",
    "build_no_simple_beth_companion_certificate",
    "build_phi_witness",
    "build_pointwise_stabilizer_automorphism",
    "build_section2_quotient_obstruction",
    "build_trivial_amalgamation_witness",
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
