"""Select editorial actions and check private review records without printing content."""
import argparse
import json
from pathlib import Path

MATRIX = Path(__file__).resolve().parents[1]/"references/manuscript-matrix.md"


def rows():
    for line in MATRIX.read_text(encoding="utf8").splitlines()[6:]:
        key, tasks, action, practice = map(str.strip, line.strip("|").split("|"))
        yield key, tasks.split(), action, practice


def select(tasks):
    tasks = set(tasks)
    if "submit" in tasks:
        tasks.add("integrity")
    return {key: action + (" Check " + cases if cases else "")
            for key, routes, action, cases in rows() if tasks.intersection(routes)}


def unresolved(tasks, record):
    pending = []
    for key in select(tasks):
        entry = record.get(key, {})
        if entry.get("status") not in ("verified", "inapplicable") or not entry.get("basis", "").strip():
            pending.append(key)
    return pending


if __name__ == "__main__":
    from work_order import ROUTES
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tasks", nargs="+", choices=ROUTES)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args()
    if args.record:
        pending = unresolved(args.tasks, json.loads(args.record.read_text(encoding="utf-8-sig")))
        if pending:
            raise SystemExit("Unresolved checks: " + ", ".join(pending))
        print("Record complete. Verify evidence independently.")
    else:
        for key, action in select(args.tasks):
            print(key, action)
