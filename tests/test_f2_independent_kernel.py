import unittest
from pathlib import Path

from artmat_formal_f2 import verify


class F2IndependentKernelTests(unittest.TestCase):
    def test_f2_semantic_kernel_passes_and_does_not_claim_lean(self):
        report = verify(Path(__file__).parents[1])
        self.assertEqual(report["status"], "PASS-SIM")
        self.assertFalse(report["pinned_lean_verified"])
        self.assertGreater(report["atom_and_conjunction_checks"], 0)
        self.assertGreater(report["existential_witness_checks"], 0)
