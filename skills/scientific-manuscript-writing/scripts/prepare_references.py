"""Prepare source images in a private review directory. Requires Pillow."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from PIL import Image

catalog = json.loads((Path(__file__).resolve().parents[1] / "references/reference-images.json").read_text("utf8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(root, keys, offline=False):
    directory = root / "sources"
    directory.mkdir(parents=True, exist_ok=True)
    for key in keys:
        name, url, expected = catalog[key]
        path = directory / f"{key}.png"
        if not path.exists():
            if offline:
                raise ValueError(f"Missing cached original {key}")
            data = subprocess.check_output(["curl", "-fsS", "--max-time", "60", url])
            if hashlib.sha256(data).hexdigest() != expected:
                raise ValueError(f"Source {key} changed. Review the new original first.")
            path.write_bytes(data)
        if digest(path) != expected:
            raise ValueError(f"Reference {key} does not match catalog")
        with Image.open(path) as im:
            im.verify()
        print(key, name, path.resolve())


def verify_sources(folder, record):
    ids = record.get("reference_ids")
    if not isinstance(ids, list) or not ids:
        raise ValueError("Missing catalog reference_ids")
    for key in ids:
        if not isinstance(key, str) or key not in catalog:
            raise ValueError("Unknown reference ID")
        source = folder.parent / "sources" / f"{key}.png"
        if not source.is_file() or digest(source) != catalog[key][2]:
            raise ValueError(f"Missing or altered original {key}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    prepare(args.review, args.ids or list(catalog), args.offline)
