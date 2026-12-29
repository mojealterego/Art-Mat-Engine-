import ArtMatEngine.Section3

namespace ArtMatEngine

example : ∀ x : S2C8, ∃ y : S2C8, s2PP x y ∧
    ∀ z, s2PP x z → z = y := s2_pp_total_unique

example : s2CClosed := s2_C_is_closed

example : Equivalence s2Theta ∧
    s2BinaryRespects s2Meet ∧ s2BinaryRespects s2Join ∧
    s2BinaryRespects s2Implication ∧ s2BinaryRespects s2Plus ∧
    s2BinaryRespects s2Multiply ∧ s2UnaryRespects s2Box ∧
    s2UnaryRespects s2Diamond ∧ s2UnaryRespects s2Implicit :=
  s2_theta_is_congruence_on_C

example : s2Theta S2C8.a6 S2C8.one ∧
    ¬ s2Theta (s2Multiply S2C8.a4 S2C8.a6)
      (s2Multiply S2C8.a4 S2C8.one) :=
  s2_theta_not_congruence_on_A

example : s2QPP (s2QuotientMap S2C8.zero) (s2QuotientMap S2C8.one) ∧
    s2QImplicit (s2QuotientMap S2C8.zero) =
      s2QuotientMap S2C8.a3 ∧
    s2QuotientMap S2C8.one ≠ s2QuotientMap S2C8.a3 :=
  s2_quotient_obstruction

example (x y z : S3A2) :
    s3LeB (s3Meet x z) y = true ↔
      s3LeB z (s3Implication x y) = true :=
  s3_heyting_adjunction x y z

example : ∀ x, s3Sigma (s3Sigma x) = x := s3_sigma_involutive
example := s3_sigma_preserves_heyting_signature

end ArtMatEngine
