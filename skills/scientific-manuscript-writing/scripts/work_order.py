"""Print a task-specific work order and the matching original prompt sections."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "plan": ([1,2], "evidence-and-workflow writing-and-contribution", "Map the decision or mechanism to the comparison, population and evidence."),
    "write": ([1,2,3,4,5,6,7,12], "writing-and-contribution", "Trace each question to an answer and each headline back to evidence. Check the claim against the strongest contrary result and read topic sentences alone."),
    "si": ([5,7,10,11,12], "si-and-captions", "Follow first citation order. Read the SI as an independent narrative."),
    "response": ([2,3,4,5], "writing-and-contribution", "Map each request to answer, evidence and final location."),
    "figure": ([7,8,9,10,13], "figure-design figure-layout visual-exemplars plot-notebook", "Render three colour trials per selected structure per references/composite.md, use figure_palette.groups(), check_palette(fig) before and check_render(path) after each PNG export. Prepare sources before rendering, compare alternatives and verify the set."),
    "framework": ([7,8,9,10], "figure-design figure-layout visual-exemplars", "Read references/framework.md and run check_framework.py. Generate a reference, separate transparent assets and editable labels. Verify the arrows."),
    "word": ([5,10,14], "word-template", "Use the supplied DOCX as the base. Check XML, native editing and final pages."),
    "integrity": ([2,5,12], "evidence-and-workflow", "Check source integrity, contributions and prior dissemination."),
    "graphical": ([7,8,9,10,13], "figure-design composite", "Verify journal brief. Add framework for conceptual art or figure for data."),
    "submit": ([1,2,5,12], "self-validation", "Audit submission readiness and publisher requirements. Draft only."),
    "editor": ([2,3,4], "writing-and-contribution", "Draft a status inquiry or appeal only after checking the current channel and policy."),
    "review": ([15,16], "self-validation", "Freeze independent reports before integration. Repeat affected checks on final files.")
}

def order(tasks, full=True):
    from manuscript_review import select
    tasks = list(dict.fromkeys(tasks))
    if "submit" in tasks and "integrity" not in tasks:
        tasks.append("integrity")
    parts = re.split(r"(?m)^## (?=\d+\. )", (ROOT/"references/master-prompt.md").read_text(encoding="utf8"))
    assert [int(x.split(".")[0]) for x in parts[1:]] == list(range(1,17))
    sections, docs = set(), []
    for key in dict.fromkeys([*tasks, "review"]):
        nums, refs, action = ROUTES[key]
        sections.update(nums)
        docs.extend(refs.split())
        yield f"- {key}: {action}"
    if sections.intersection({1, 3, 5, 7}):
        docs.append("revision-audit")
        yield "For edits preserve originals, run check_revision.py and include revisions in the delivery plan."
    for name in dict.fromkeys(docs):
        path = ROOT / "references" / (name + ".md")
        if not path.is_file():
            raise FileNotFoundError(path)
        yield f"Read {path}"
    yield "Start with references/story-design.md for quantitative work."
    yield "Use references/manuscript-matrix.md. Run python scripts/manuscript_review.py " + " ".join(tasks)
    if set(tasks).intersection({"plan", "write", "review", "submit"}) and (not full or 1 not in sections):
        start = parts[1].index("### 科研主线复核")
        yield parts[1][start:parts[1].index("\n\n", parts[1].index("复读时先只看", start))]
    if full:
        for key, action in select(tasks).items():
            yield f"[{key}] {action}"
    if not full:
        yield "Master prompt sections for review: " + ", ".join(map(str, sorted(sections)))
        return
    yield parts[0]
    for i in sorted(sections):
        yield "## " + parts[i]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tasks", nargs="+", choices=ROUTES)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    print("\n".join(order(args.tasks, args.full)))
