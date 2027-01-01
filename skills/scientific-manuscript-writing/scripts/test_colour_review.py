import unittest
import tempfile
from pathlib import Path
from PIL import Image
from colour_review import diagnose, profile, verify_colour_trials

class ReviewTests(unittest.TestCase):
    def test_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ["final","tone1","tone2"]:
                Image.new("RGB",(15,15),"#42779A").save(root/(name+".png"))
            self.assertEqual(profile(root/"final.png"), {"#42779A":100})
            with self.assertRaisesRegex(ValueError, "distinct"):
                verify_colour_trials(root)
            for i,c in enumerate(["#508D76","#C4646C"],1):
                Image.new("RGB",(15,15),c).save(root/f"tone{i}.png")
            with self.assertRaisesRegex(ValueError, "comparison"):
                verify_colour_trials(root)
            (root/"colour.md").write_text("review")
            verify_colour_trials(root)

    def test_context(self):
        a,b="#42779A","#6579A7"
        notes=diagnose({a: 10,b: 1},[a],[b],[(a,b)])
        self.assertTrue(any("Context" in n for n in notes))
        self.assertTrue(any("grey" in n for n in notes))
        self.assertFalse(any("Context" in n for n in diagnose({a:10,b:1},[b],[a])))
