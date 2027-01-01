import unittest
from pathlib import Path

from artmat_lean419 import compile_f2


class ArtMatLean419ProfileTests(unittest.TestCase):
    def test_profile_emits_deterministic_f2_receipt(self):
        receipt = compile_f2(Path(__file__).parents[1])
        self.assertEqual(receipt["profile_version"], "4.19.0-artmat-f2.1")
        self.assertEqual(receipt["upstream_contract"], "leanprover/lean4:v4.19.0")
        self.assertEqual(receipt["status"], "PASS-SIM")
        self.assertFalse(receipt["full_lean_compiler"])
        self.assertEqual(receipt["semantic_report"]["status"], "PASS-SIM")
        self.assertEqual(len(receipt["source_sha256"]), 64)
