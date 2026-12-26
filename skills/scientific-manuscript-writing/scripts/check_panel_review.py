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


if __name__ == "__main__":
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
