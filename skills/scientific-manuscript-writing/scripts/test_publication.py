"""Synthetic regression cases for the bundled Word template. No external files required."""
import io
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from validate_docx import NS, q, toggle_is_on, validate, validate_cross_references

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

    def test_editing_marks(self):
        for flag in ("keepNext", "keepLines", "pageBreakBefore", "suppressAutoHyphens"):
            for value in ("1", "off"):
                with self.subTest(flag=flag, value=value):
                    buf = io.BytesIO()
                    with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(buf, "w") as dst:
                        for name in src.namelist():
                            data = src.read(name)
                            if name == "word/stylesWithEffects.xml":
                                root = ET.fromstring(data)
                                ET.SubElement(root.find(".//w:pPr", NS), q("w", flag), {q("w", "val"): value})
                                data = ET.tostring(root)
                            dst.writestr(name, data)
                    self.assertEqual(any(flag in e for e in validate(buf)), value == "1")

    def test_raw_story_text(self):
        for mark in "\u00a0\u202f\u2007\u200b\u2060\ufeff":
            buf = io.BytesIO()
            with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(buf, "w") as dst:
                for name in src.namelist():
                    dst.writestr(name, src.read(name))
                dst.writestr("word/header99.xml", (
                    f'<w:hdr xmlns:w="{NS["w"]}"><w:p><w:pPr><w:keepNext/></w:pPr>'
                    f'<w:r><w:t>Fig.&#{ord(mark)};1  A</w:t><w:br/></w:r></w:p></w:hdr>'
                ))
            for mode in (True, False):
                errors = validate(buf, native_only=mode)
                for issue in (f"U+{ord(mark):04X}", "manual line break", "consecutive spaces", "keepNext"):
                    self.assertTrue(any("header99" in e and issue in e for e in errors), issue)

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

    def test_template_replacement_safety(self):
        with zipfile.ZipFile(TEMPLATE) as archive:
            doc = ET.fromstring(archive.read("word/document.xml"))
            for name in ("word/styles.xml", "word/stylesWithEffects.xml"):
                styles = ET.fromstring(archive.read(name))
                self.assertIsNone(styles.find(".//w:style[@w:styleId='Title']/w:pPr/w:pBdr", NS))
        self.assertFalse(doc.findall(".//w:br[@w:type='page']", NS))
        self.assertEqual(len(doc.findall(".//w:sectPr", NS)), 3)
        for run in doc.findall(".//w:r", NS):
            text = "".join(t.text or "" for t in run.findall("w:t", NS))
            if "[" in text:
                self.assertIsNone(run.find("w:rPr/w:color[@w:val='595959']", NS))
                self.assertFalse(toggle_is_on(run.find("w:rPr/w:i", NS)))
        paragraphs = doc.findall(".//w:p", NS)
        text = ["".join(t.text or "" for t in p.findall(".//w:t", NS)) for p in paragraphs]
        self.assertNotIn("\u00a0", "".join(text))
        main = text[:text.index("Supplementary Information for")]
        self.assertTrue(any("Table S1" in t for t in main))
        table = next(i for i,t in enumerate(text) if t.startswith("Table S1 |"))
        self.assertIn("Table S1", text[table-1])

    def test_words_after_panel_range(self):
        for tail, expected in [(" and explain", False), (" and d", True)]:
            p = ET.Element(q("w", "p"))
            first = ET.SubElement(p, q("w", "r"))
            ET.SubElement(ET.SubElement(first, q("w", "rPr")), q("w", "b"))
            ET.SubElement(first, q("w", "t")).text = "Figs. 2a–c"
            ET.SubElement(ET.SubElement(p, q("w", "r")), q("w", "t")).text = tail
            errors = []
            validate_cross_references(p, 1, {}, errors)
            self.assertEqual(bool(errors), expected)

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
