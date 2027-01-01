"""Check local review evidence for a triggered panel. Keep all outputs private."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops


def compare(original, candidate):
    with Image.open(original) as a, Image.open(candidate) as b:
        width = min(a.width, b.width)
        views = []
        for im in (a, b):
            rgba = im.convert("RGBA")
            view = Image.new("RGB", im.size, "white")
            view.paste(rgba, mask=rgba.getchannel("A"))
            views.append(view.resize((width, round(im.height * width / im.width))))
    # A duplicate cannot establish that a redesign was considered.
    if views[0].size == views[1].size and not ImageChops.difference(*views).getbbox():
        raise ValueError("Identical rendered views. Supply a structural alternative.")
    board = Image.new("RGB", (2 * width + 16, max(v.height for v in views)), "white")
    for i, view in enumerate(views):
        board.paste(view, (i * (width + 16), 0))
    return board


def check(record):
    for field in ("panel", "trigger", "structural_change", "tradeoff"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            raise ValueError(f"Missing review field: {field}")
    if record.get("choice") not in ("original", "candidate"):
        raise ValueError("Choose original or candidate after inspecting the comparison.")
    for field in ("matched_data", "matched_type_size", "evidence_preserved", "legible"):
        if record.get(field) is not True:
            raise ValueError(f"Unconfirmed review: {field}")


def verify_plate(folder, record):
    """Bind the decision to the exact rendered candidates and final PNG."""
    from hashlib import sha256
    from prepare_references import verify_sources
    verify_sources(folder, record)
    check(record)

    for field in ("reference_source", "observed_detail", "transfer", "portfolio_check", "independent_review"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            raise ValueError(f"Missing visual evidence: {field}")
    if record.get("viewed") is not True or record.get("independent_pass") is not True:
        raise ValueError("Reference inspection or independent review pending")
    for field in ("hierarchy", "labels", "visual_difference", "final_recheck"):
        if not str(record.get(field, "")).strip():
            raise ValueError(f"Missing decision: {field}")
    seen = set()
    for key in ("original", "candidate"):
        path = folder / (key + ".png")
        with Image.open(path) as im:
            seen.add((im.size, sha256(im.convert("RGB").tobytes()).digest()))
        if sha256(path.read_bytes()).hexdigest() != record.get(key + "_sha256"):
            raise ValueError("Render changed. Repeat visual review.")
    if len(seen) != 2:
        raise ValueError("Duplicate candidates")
    if (folder / "final.png").read_bytes() != (folder / (record["choice"] + ".png")).read_bytes():
        raise ValueError("Final differs from reviewed choice")


def verify_set(root):
    ids = set()
    for path in root.glob("*/decision.json"):
        record = json.loads(path.read_text("utf-8-sig"))
        verify_plate(path.parent, record)
        ids.update(record["reference_ids"])
    if len(ids) < 2:
        raise ValueError("Review two complementary originals across the set")


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["--set"]:
        verify_set(Path(sys.argv[2]))
        print("Set records verified. Confirm all intended plates were included.")
        sys.exit(0)
    if sys.argv[1:2] == ["--plate"]:
        folder = Path(sys.argv[2])
        verify_plate(folder, json.loads((folder / "decision.json").read_text(encoding="utf-8-sig")))
        print("Reviewed plate verified")
        sys.exit(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("board", type=Path)
    parser.add_argument("--review", type=Path)
    args = parser.parse_args()
    if args.board.resolve() in {p.resolve() for p in (args.original, args.candidate, args.review) if p}:
        parser.error("Choose a separate comparison file.")
    try:
        board = compare(args.original, args.candidate)
        board.save(args.board, format="PNG")
        if not args.review:
            parser.error("Comparison ready. Inspect both views and supply --review before sign-off.")
        check(json.loads(args.review.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print("Review evidence complete. Scientific and visual judgments are reviewer-supplied.")
