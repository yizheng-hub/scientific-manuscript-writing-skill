from pathlib import Path
import tempfile
import unittest
from work_order import ROUTES, order
from check_delivery import check

class WorkflowTests(unittest.TestCase):
    def test_routes(self):
        for key in ROUTES:
            text = "\n".join(order([key]))
            self.assertIn("## 16.", text)
        self.assertNotIn("## 14.", "\n".join(order(["response"])))
        self.assertIn("## 14.", "\n".join(order(["word"])))

    def test_missing_export(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaises(ValueError):
                check(root, {})
            plan = {"texts":["a.txt"],"plates":{"1":"one.png"}}
            self.assertEqual(len(check(root,plan)),2)
            (root/"a.txt").write_text("draft")
            self.assertEqual(len(check(root,plan)),1)
            folder = root/"REVIEW"/"1"
            folder.mkdir(parents=True)
            (folder/"decision.json").write_text("{}")
            (folder/"final.png").write_bytes(b"reviewed")
            (root/"one.png").write_bytes(b"changed")
            self.assertIn("differs",check(root,plan)[0])
