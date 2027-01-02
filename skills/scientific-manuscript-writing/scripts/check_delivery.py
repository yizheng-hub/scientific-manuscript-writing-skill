"""Check the requested inventory, never infer it from the output directory."""
import argparse
import json
from pathlib import Path
from check_panel_review import verify_set
from validate_docx import validate

def check(root, plan):
    from check_revision import review_errors
    errors = review_errors(root, plan)
    if not plan.get("plates") and not plan.get("documents") and not plan.get("texts"):
        raise ValueError("Declare requested outputs before review")
    for name in plan.get("texts", []):
        file = root / name
        if not file.is_file() or not file.read_text(encoding="utf-8-sig").strip():
            errors.append(f"Missing text: {name}")
    for name in plan.get("documents", []):
        file = root / name
        if not file.is_file():
            errors.append(f"Missing Word file: {name}")
            continue
        for native in (False, True):
            errors.extend(validate(file, review=plan.get("line_numbers", True), native_only=native))
    plates = plan.get("plates", {})
    manifests = plan.get("frameworks", {})
    decks = set()
    for key, name in manifests.items():
        from check_framework import verify
        try:
            manifest = (root/name).resolve()
            if root.resolve() not in manifest.parents:
                raise ValueError("Nonlocal framework manifest")
            cache = Path.home()/".codex"/"generated_images"
            if not cache.is_dir():
                raise ValueError("Independent generation cache unavailable. Provenance unverified")
            deck, export = verify(manifest, cache)
            if key not in plates or export != (root/plates[key]).resolve():
                raise ValueError("Framework export differs from requested plate")
            decks.add(deck)
        except (KeyError, ValueError, OSError, TypeError) as exc:
            errors.append(f"Framework {key}: {exc}")
    for deck in root.glob("*.pptx"):
        if not deck.name.startswith("~$") and deck.resolve() not in decks:
            errors.append(f"Unverified PPTX: {deck.name}")
    if plates:
        review = root / plan.get("review", "REVIEW")
        for key, name in plates.items():
            folder = review / key
            shown = root / name
            if not (folder / "decision.json").is_file() or not (folder / "final.png").is_file():
                errors.append(f"Missing reviewed plate: {key}")
            elif not shown.is_file() or shown.read_bytes() != (folder / "final.png").read_bytes():
                errors.append(f"Export differs from approved plate: {name}")
            else:
                from figure_palette import check_render
                try:
                    from colour_review import verify_colour_trials
                    verify_colour_trials(folder)
                    check_render(shown, plan.get("render_review", {}).get(key))
                except ValueError as exc:
                    errors.append(f"{name}: {exc}")
        if not errors:
            verify_set(review)
    return errors

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    issues = check(args.plan.parent, json.loads(args.plan.read_text(encoding="utf-8-sig")))
    if issues:
        raise SystemExit("\n".join(issues))
    print("Inventory and scripted checks passed. Confirm human or agent reviews separately.")
