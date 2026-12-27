"""Local bridge to a trusted AgentFigureGallery checkout. No uploads or downloads."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path.home() / ".local/share/scientific-manuscript-writing/AgentFigureGallery"
    parser.add_argument("--root", default=os.getenv("AGENTFIGUREGALLERY_ROOT", str(default)))
    sub = parser.add_subparsers(dest="mode", required=True)
    find = sub.add_parser("find")
    find.add_argument("types", nargs="+")
    find.add_argument("--out", type=Path, required=True)
    find.add_argument("--task", default="")
    audit = sub.add_parser("inspect")
    audit.add_argument("files", type=Path, nargs="+")
    feedback = sub.add_parser("feedback")
    feedback.add_argument("action", choices=["like", "reject", "select"])
    feedback.add_argument("identifier")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    index = root / "data/reference_candidate_index.json"
    if not (root / "agentfiguregallery/inspector.py").is_file() or not index.is_file():
        parser.error("Incomplete gallery checkout. Use the bundled atlas.")
    sys.path.insert(0, str(root))
    from agentfiguregallery import evolution as taste, taxonomy, inspector
    from PIL import Image, ImageDraw

    if args.mode == "inspect":
        failed = False
        for path in args.files:
            result = inspector.inspect_figure(path, root=root, make_crops=False)
            print(path.name, json.dumps(result["metrics"]), result["findings"])
            failed |= not result["ok"]
        return int(failed)
    pool = json.loads(index.read_text(encoding="utf-8"))["candidates"]
    if args.mode == "feedback":
        item = next((c for c in pool if c["stable_candidate_id"] == args.identifier), None)
        if item is None:
            parser.error("Unknown public candidate ID")
        taste.record_preference_signal(root, action=args.action, candidates=[item],
                                       plot_type=item["plot_type"])
        return
    profile = taste.load_taste_profile(root)
    rows = []
    fingerprints = set()
    for family in dict.fromkeys(args.types):
        intent = taxonomy.infer_query_intent(args.task, family)
        ranked = []
        for c in pool:
            if c["plot_type"] != family or not taxonomy.quality_assessment(c)["passes"]:
                continue
            preview = (root / c["preview_path"]).resolve()
            if not preview.is_relative_to(root) or not preview.is_file():
                continue
            if not taxonomy.visual_matrix_assessment(root, c, family)["passes"]:
                continue
            boost, _ = taste.score_candidate_with_taste(root, c, profile, enable_visual=False)
            relevance, _ = taxonomy.candidate_relevance(c, intent)
            ranked.append((float(c["quality_score"]) + relevance + boost, c))
        seen = set()
        for _, c in sorted(ranked, key=lambda pair: -pair[0]):
            if c["source_repo"] in seen:
                continue
            digest = hashlib.sha256((root / c["preview_path"]).read_bytes()).digest()
            if digest in fingerprints:
                continue
            fingerprints.add(digest)
            seen.add(c["source_repo"])
            rows.append({key: c[key] for key in (
                "stable_candidate_id", "source_repo", "plot_type", "preview_path"
            )})
            if len(seen) == 3:
                break
        if not seen:
            print(f"No matches for {family}. Use the atlas.", file=sys.stderr)
    if not rows:
        return 1
    sheet = Image.new("RGB", (1260, 330 * ((len(rows) + 2) // 3)), "white")
    draw = ImageDraw.Draw(sheet)
    for i, row in enumerate(rows):
        x, y = i % 3 * 420, i // 3 * 330
        with Image.open(root / row["preview_path"]) as im:
            im.thumbnail((410, 295))
            sheet.paste(im, (x + (420 - im.width)//2, y + (295 - im.height)//2),
                        im.getchannel("A") if "A" in im.getbands() else None)
        draw.text((x + 6, y + 300), row["stable_candidate_id"] + " " + row["plot_type"], fill="black")
    args.out.mkdir(parents=True, exist_ok=True)
    sheet.save(args.out / "references.png")
    (args.out / "sources.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(len(rows), "references from", len(pool), "local candidates")


if __name__ == "__main__":
    sys.exit(main())
