import unittest
from pathlib import Path


class TrackFManifestTests(unittest.TestCase):
    def test_general_proof_module_is_in_default_lean_import_graph(self):
        root = Path(__file__).parents[1]
        root_imports = (root / "lean/ArtMatEngine.lean").read_text()
        source = (root / "lean/ArtMatEngine/GeneralProofs.lean").read_text()
        self.assertIn("import ArtMatEngine.GeneralProofs", root_imports)
        self.assertIn("theorem graph_unique_transport", source)
        self.assertIn("theorem graph_unique_transport_self", source)
