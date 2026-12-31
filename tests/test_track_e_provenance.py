import json
import unittest
from pathlib import Path

from artmat.simple_beth_companion import C5_PROOF_DEPENDENCIES

ROOT = Path(__file__).parents[1]


class TrackEProvenanceTests(unittest.TestCase):
    def test_registry_matches_certificate_and_has_source_versions(self):
        registry = json.loads((ROOT / "docs/research/proof-dependency-registry.json").read_text())
        self.assertEqual(registry["schema_version"], 1)
        self.assertEqual([e["id"] for e in registry["dependencies"]], [d.identifier for d in C5_PROOF_DEPENDENCIES])
        self.assertEqual(registry["base_source"]["version"], "arXiv:2512.14326v3")
        self.assertTrue(registry["base_source"]["url"].startswith("https://"))
        self.assertTrue(all(e["locator"] for e in registry["dependencies"]))

    def test_coverage_report_has_all_dependency_categories(self):
        report = json.loads((ROOT / "docs/research/proof-coverage-report.json").read_text())
        coverage = report["coverage"]
        self.assertTrue(all(coverage.values()))
        self.assertEqual(set(coverage["literature_dependency"]), {d.identifier for d in C5_PROOF_DEPENDENCIES})
        self.assertTrue(report["not_claimed"])
