import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from prepare_references import verify_sources, catalog, digest
from check_panel_review import verify_set


class SourceTests(unittest.TestCase):
    def test_missing_or_changed(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            f = root / "sources/1.png"
            f.parent.mkdir()
            record = {"reference_ids": ["1"]}
            with self.assertRaises(ValueError):
                verify_sources(root / "plate", record)
            f.write_bytes(b"fixture")
            with patch.dict(catalog, {"1": ["test", "", digest(f)]}):
                verify_sources(root / "plate", record)
                f.write_bytes(b"replacement")
                with self.assertRaises(ValueError):
                    verify_sources(root / "plate", record)

    @patch("check_panel_review.verify_plate")
    def test_one_source_repeated(self, check):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("one", "two"):
                folder = root / name
                folder.mkdir()
                f = folder / "decision.json"
                f.write_text(json.dumps({"reference_ids": ["1"]}))
            with self.assertRaises(ValueError):
                verify_set(root)
            f.write_text(json.dumps({"reference_ids": ["2"]}))
            verify_set(root)
