"""Validate a local framework manifest and every visible slide picture."""
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.enum.shapes import MSO_SHAPE_TYPE as Shape

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def verify(path, originals=None):
    root = path.resolve().parent
    data = json.loads(path.read_text(encoding="utf-8-sig"))

    def local(name):
        file = (root/name).resolve()
        require(root in file.parents and file.is_file(), "Missing or nonlocal file")
        return file

    def stamp(value):
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        require(dt.tzinfo is not None, "Missing timezone")
        return dt

    def png(record, transparent=False):
        file = local(record["file"])
        key = digest(file.read_bytes())
        require(key == record["sha256"], "Original hash mismatch")
        with Image.open(file) as im:
            require(im.format == "PNG", "Expected PNG")
            im.load()
            if transparent:
                alpha = im.convert("RGBA").getchannel("A")
                require(alpha.getextrema() == (0,255), "Missing transparent or opaque pixels")
        return key

    ref = data["reference"]
    frozen = png(ref)
    approved, assembled = map(stamp, (data["approved"], data["assembled"]))
    require(stamp(ref["generated"]) <= approved < assembled, "Invalid reference chronology")
    require(data["flow_review"].strip() and data["edit_test"].strip(), "Missing review")
    outputs = {ref["output"].strip()}
    hashes = {frozen}
    expected = {}
    require(data["objects"] and "" not in outputs, "Missing generation evidence")
    for kind in ("objects","insets"):
        for item in data.get(kind, []):
            key = png(item, kind == "objects")
            require(key not in hashes and item["names"], "Reused reference or duplicate source")
            hashes.add(key)
            if kind == "objects":
                ident = item["output"].strip()
                require(ident and ident not in outputs, "Missing distinct output")
                outputs.add(ident)
                require(approved <= stamp(item["generated"]) <= assembled, "Invalid asset chronology")
                require(item["reference_sha256"] == frozen, "Wrong reference")
            else:
                notebook = local(item["notebook"])
                require(notebook.suffix == ".ipynb" and digest(notebook.read_bytes()) == item["notebook_sha256"], "Invalid inset")
            for name in item["names"]:
                require(name.strip() and name not in expected, "Duplicate picture name")
                expected[name] = key

    if originals is not None:
        for item in [ref, *data["objects"]]:
            name = item["output"]
            require(Path(name).name == name and not any(c in name for c in "*?[]"), "Invalid output filename")
            matches = [f for f in originals.rglob(name) if f.is_file() and root not in f.resolve().parents]
            require(any(digest(f.read_bytes()) == item["sha256"] for f in matches),
                    "No matching independent generation output")
    deck = local(data["deck"])
    slides = Presentation(str(deck)).slides
    require(len(slides) == 1, "One framework slide per manifest")
    slide = slides[0]
    labels = links = 0
    for part in (slide, slide.slide_layout, slide.slide_layout.slide_master):
        require(not part._element.xpath(".//p:bg//a:blip"), "Raster background")
        if part is not slide:
            require(not part._element.xpath(".//p:pic"), "Inherited picture")
    require(not slide._element.xpath(".//a:blip[@r:link]"), "External image")
    for shape in slide.shapes:
        if shape.shape_type == Shape.PICTURE:
            require(expected.pop(shape.name,None) == digest(shape.image.blob), "Unmapped or modified picture")
        elif shape.shape_type == Shape.TEXT_BOX:
            require(shape.text.strip() and shape.fill.type in (None, MSO_FILL.BACKGROUND), "Empty or filled text box")
            for para in shape.text_frame.paragraphs:
                for run in para.runs:
                    if run.text.strip():
                        require(run.font.name == "Times New Roman", "Set native label font")
                        labels += 1
        elif shape.shape_type == Shape.LINE:
            links += 1
        else:
            raise ValueError("Unsupported slide object: "+shape.name)
    require(not expected and labels and links, "Missing pictures, labels or links")
    export = local(data["export"])
    require(png({"file":data["export"],"sha256":data["export_sha256"]}) not in hashes, "Export is a source image")
    return deck, export

if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv)>2 else None)
    print("Manifest, PNG and PPTX checks passed. Independently confirm tool history and rendering.")
