import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile
from check_revision import audit
from check_delivery import check


class RevisionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.a, self.b = self.root/"a.txt", self.root/"b.txt"

    def compare(self, old, new, terms=()):
        self.a.write_text(old, encoding="utf8")
        self.b.write_text(new, encoding="utf8")
        return audit(self.a, self.b, terms)

    def test_drift(self):
        for old,new,key in [
            ("−0.20","0.2","quantity"),("12 mg","12 g","units"),
            ("x ≤ y","x ≥ y","math"), ("Fig. 2a","Fig. 2b","references"),
            ("[2,4]","[2,5]","references"),("may increase","increases","qualification"),
            ("did not rise","rose","qualification"),("相关","导致","claim"),
            ("significantly reduced","reduced","claim"),("higher","lower","comparison"),
            ("accuracy","precision","term"),("A follows B","B follows A","context")]:
            with self.subTest(key=key):
                result = self.compare(old,new,["accuracy"])
                self.assertIn(key,result["changes"][0]["risks"])

    def test_docx(self):
        for tag, name in zip(["sup","sub"],["a.docx","b.docx"]):
            with ZipFile(self.root/name,"w") as z:
                z.writestr("word/document.xml", f'<document><tbl><p><oMath><{tag}><t>x</t></{tag}></oMath></p></tbl></document>')
        result = audit(self.root/"a.docx",self.root/"b.docx")
        self.assertIn("equation",result["changes"][0]["risks"])

    def test_review(self):
        report = self.compare("Sample alpha fell.","Sample beta fell.")
        self.assertNotIn("Sample",json.dumps(report))
        spec = {"before":"a.txt","revision":report["revision"]}
        plan = {"texts":["b.txt"],"revisions":{"b.txt":spec}}
        self.assertTrue(check(self.root,plan))
        spec["decisions"] = {"1":{"status":"authorized","basis":"Verified corrected sample ID."}}
        self.assertFalse(check(self.root,plan))
        self.b.write_text("Changed again.")
        self.assertTrue(check(self.root,plan))

    def test_prose(self):
        text = "The implementation of measurement and identification."
        report = self.compare(text,text)
        self.assertEqual(report["changes"],[])
        self.assertEqual(report["style_review"],[1])

    def test_adjacent_changes(self):
        report = self.compare("May rise.\n12 mg","Will rise.\n12 g")
        self.assertEqual(len(report["changes"]),2)
        self.assertTrue(check(self.root, {"mode":"revision","texts":["b.txt"]}))
