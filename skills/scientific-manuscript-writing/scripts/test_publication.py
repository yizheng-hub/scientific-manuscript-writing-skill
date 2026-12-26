"""Synthetic regression cases for the bundled Word template. No external files required."""
import io
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from validate_docx import NS, q, validate, validate_cross_references

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "Manuscript Template.docx"


def altered(part, xpath, attribute, value):
    buf = io.BytesIO()
    with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(buf, "w") as dst:
        for name in src.namelist():
            data = src.read(name)
            if name == "word/" + part + ".xml":
                root = ET.fromstring(data)
                nodes = root.findall(xpath, NS)
                assert nodes
                if attribute is None:
                    for parent in root.iter():
                        for child in list(parent):
                            if child in nodes:
                                parent.remove(child)
                else:
                    for node in nodes:
                        node.set(q("w", attribute), value)
                data = ET.tostring(root)
            dst.writestr(name, data)
    return buf


class PublicationTests(unittest.TestCase):
    def test_template(self):
        self.assertEqual(validate(TEMPLATE), [])

    def test_all_sections(self):
        missing = altered("document", ".//w:lnNumType", None, None)
        self.assertEqual(sum("continuous line" in e for e in validate(missing)), 2)
        sample = altered("document", ".//w:lnNumType", "restart", "newPage")
        self.assertEqual(sum("continuous line" in e for e in validate(sample)), 2)
        self.assertEqual(validate(sample, review=False), [])

    def test_corruption(self):
        cases = [
            ("document", ".//w:p[w:pPr]/w:pPr/w:spacing", "before", "0", "before table title"),
            ("document", ".//w:rPr/w:sz", "val", "22", "10.5 pt note"),
            ("document", ".//w:rPr/w:b", "val", "0", "bold Note:"),
            ("document", ".//w:rPr/w:b", "val", "0", "caption identifier"),

            ("document", ".//w:lnNumType", "start", "1", "continuous line"),
            ("styles", ".//w:rFonts", "asciiTheme", "majorHAnsi", "theme font"),
            ("styles", ".//w:style[@w:styleId='LineNumber']//w:rFonts", "ascii", "Arial", "Line Number"),
            ("footer1", ".//w:rFonts", "hAnsi", "Arial", "footer1"),
            ("document", ".//w:rFonts", "cs", "Arial", "unexpected cs"),
            ("styles", ".//w:style[@w:styleId='Heading1']/w:rPr/w:b", "val", "0", "must be bold"),
        ]
        for *args, message in cases:
            with self.subTest(args=args):
                self.assertTrue(any(message in e for e in validate(altered(*args))))

    def test_mixed_references(self):
        for flags in [(True, False, True), (False, False, True), (True, True, True), (True, False, False)]:
            p = ET.Element(q("w", "p"))
            for bold, text in zip(flags, ["Supplementary Note 2", " and ", "Fig. 3"]):
                run = ET.SubElement(p, q("w", "r"))
                if bold:
                    ET.SubElement(ET.SubElement(run, q("w", "rPr")), q("w", "b"))
                ET.SubElement(run, q("w", "t")).text = text
            errors = []
            validate_cross_references(p, 1, {}, errors)
            self.assertEqual(bool(errors), flags != (True, False, True))


if __name__ == "__main__":
    unittest.main()
