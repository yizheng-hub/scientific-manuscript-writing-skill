"""Synthetic parser fixtures only. No illustration assets are distributed."""
import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_CONNECTOR
from check_framework import digest, verify

class FrameworkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root/"manifest.json"
        def image(name, colour):
            im = Image.new("RGBA",(16,16),colour)
            im.putpixel((0,0),(0,0,0,0))
            file = self.root/name
            im.save(file)
            return digest(file.read_bytes())
        ref = image("ref.png","white")
        obj = image("asset.png","blue")
        self.deck = Presentation()
        self.shapes = self.deck.slides.add_slide(self.deck.slide_layouts[6]).shapes
        self.pic = self.shapes.add_picture(str(self.root/"asset.png"),100,100)
        self.pic.name = "asset"
        label = self.shapes.add_textbox(1,1,100,100)
        label.text = "Sample"
        label.text_frame.paragraphs[0].runs[0].font.name = "Times New Roman"
        self.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,0,0,10,10)
        times = [f"2000-01-01T00:00:0{i}Z" for i in range(4)]
        self.data = dict(reference=dict(file="ref.png",sha256=ref,generated=times[0],output="fixture1"),
                         approved=times[1],flow_review="fixture",edit_test="fixture",
                         objects=[dict(file="asset.png",sha256=obj,names=["asset"],output="fixture2",
                                       generated=times[2],reference_sha256=ref)],
                         deck="test.pptx",assembled=times[3],export="export.png",
                         export_sha256=image("export.png","red"))

    def run_check(self):
        self.deck.save(self.root/"test.pptx")
        self.path.write_text(json.dumps(self.data))
        verify(self.path)

    def test_valid_structure(self):
        self.run_check()

    def test_order(self):
        self.data["objects"][0]["generated"] = self.data["reference"]["generated"]
        with self.assertRaisesRegex(ValueError,"chronology"):
            self.run_check()

    def test_replaced_picture(self):
        self.pic.name = "unexpected"
        with self.assertRaisesRegex(ValueError,"Unmapped"):
            self.run_check()

    def test_opaque(self):
        path = self.root/"asset.png"
        Image.new("RGB",(16,16),"white").save(path)
        self.data["objects"][0]["sha256"] = digest(path.read_bytes())
        with self.assertRaisesRegex(ValueError,"transparent"):
            self.run_check()

    def test_native_shape(self):
        from pptx.enum.shapes import MSO_SHAPE
        self.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,20,20)
        with self.assertRaisesRegex(ValueError,"Unsupported"):
            self.run_check()

    def test_independent_outputs(self):
        self.run_check()
        with tempfile.TemporaryDirectory() as cache:
            with self.assertRaisesRegex(ValueError, "independent"):
                verify(self.path, Path(cache))
            for item in [self.data["reference"],*self.data["objects"]]:
                (Path(cache)/item["output"]).write_bytes((self.root/item["file"]).read_bytes())
            verify(self.path, Path(cache))
