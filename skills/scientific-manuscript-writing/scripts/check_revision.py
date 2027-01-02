"""Local revision review. Emit locations and categories, never manuscript text."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

PATTERNS = {
    "quantity": r"[+−-]?(?:\d+(?:[.,]\d+)*|\.\d+)(?:[eE][+−-]?\d+)?[%‰]?",
    "units": r"(?<![A-Za-z])(?:[kMmunµμG]?(?:g|m|s|L|W|Wh|Pa|Hz|mol)|kg|mg|mm|km|h|min|yr|°C|K|USD|ppm)(?:[²³⁻¹⁰⁴⁵⁶⁷⁸⁹]+)?(?![A-Za-z])",
    "math": r"\$\$?[^$]+\$\$?|\\(?:\(.+?\\\)|\[.+?\\\])|[≤≥≠≈±<>×÷=^_−+*/]|[A-Za-z]\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹₀-₉]+",
    "references": r"(?i:\b(?:fig(?:ure)?s?|table|eq(?:uation)?|panel|section)\.?\s*\(?[as]?\d*[a-z]\b|\b(?:fig(?:ure)?s?|table|eq(?:uation)?|section)\.?\s*\(?s?\d+(?:\(?[a-z]\)?)?)|\[[^\]]+\]|\([^()]*(?:19|20)\d\d[a-z]?[^()]*\)|\\(?:cite\w*|ref|eqref)\{[^}]+\}|(?:图|表|式)\s*S?\d+[a-z]?",
    "qualification": r"(?i:\b(?:no|not|never|without|only|except|unless|excluded?|may|might|could|possibly|likely|suggest\w*|appear\w*|estimated?|approximately|adjusted|unadjusted)\b)|未|没有|仅|可能|排除|提示|估计",
    "claim": r"(?i:\b(?:caus\w+|led to|leads? to|associat\w*|correlat\w*|significant\w*|demonstrat\w+|prov(?:e|es|ed|en)|robust|generaliz\w+|predict\w+)\b)|导致|显著|相关|证明|预测",
    "comparison": r"(?i:\b(?:increas\w*|decreas\w*|reduc\w*|higher|lower|greater|less|more|versus|vs|before|after|baseline|control|median|mean|per|weighted|unweighted)\b)|增加|减少|提高|降低|对照|基线|中位数|平均",
}

def blocks(path):
    if path.suffix.lower() in (".txt", ".md", ".tex"):
        return [s.strip() for s in path.read_text("utf-8-sig").splitlines() if s.strip()]
    if path.suffix.lower() != ".docx":
        raise ValueError("Unsupported format")
    result = []
    with zipfile.ZipFile(path) as doc:
        for name in sorted(doc.namelist()):
            if not re.fullmatch(r"word/(document|footnotes|endnotes|header\d+|footer\d+)\.xml", name):
                continue
            root = ET.fromstring(doc.read(name))
            if any(root.find(".//{*}"+tag) is not None for tag in ("ins","del","moveFrom","moveTo")):
                raise ValueError("Use resolved comparison copies for tracked revisions")
            for p in root.findall(".//{*}p"):
                text = []
                for node in p.iter():
                    tag = node.tag.split("}")[-1]
                    if tag in ("t","instrText"):
                        text.append(node.text or "")
                    elif tag in ("tab","br"):
                        text.append(" ")
                    elif tag in ("vertAlign","fldSimple","footnoteReference","endnoteReference"):
                        text.append(str(sorted(node.attrib.items())))
                    elif tag == "oMath":
                        text.append("OMML:" + hashlib.sha256(ET.tostring(node)).hexdigest())
                if "".join(text).strip():
                    result.append(name+" "+"".join(text).strip())
    return result

def aligned_blocks(a, b):
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op == "replace" and j-i == l-k:
            for offset in range(j-i):
                yield op,i+offset,i+offset+1,k+offset,k+offset+1
        else:
            yield op,i,j,k,l


def audit(before, after, terms=()):
    if before.resolve() == after.resolve():
        raise ValueError("Preserve a separate original")
    if not isinstance(terms, (tuple,list)) or any(not isinstance(t,str) or not t.strip() for t in terms):
        raise ValueError("Expected a list of terms")
    a, b = blocks(before), blocks(after)
    if not a or not b:
        raise ValueError("Empty or unreadable content")
    report = {"changes": [], "style_review": []}
    for op,i,j,k,l in aligned_blocks(a,b):
        if op == "equal":
            continue
        x,y = "\n".join(a[i:j]),"\n".join(b[k:l])
        flags = [key for key,rx in PATTERNS.items() if re.findall(rx,x)!=re.findall(rx,y)]
        if re.findall(r"OMML:\w+",x)!=re.findall(r"OMML:\w+",y):
            flags.append("equation")
        if any(x.count(t)!=y.count(t) for t in terms):
            flags.append("term")
        report["changes"].append(dict(id=str(len(report["changes"])+1),operation=op,
            before=[i+1,j-i],after=[k+1,l-k],risks=flags or ["context"]))
    for i,line in enumerate(b,1):
        for sentence in re.split(r"(?<=[.!?。！？])\s+",line):
            if len(sentence.split()) > 30 or len(re.findall(r"(?i)\b\w+(?:tion|ment|ance)\b",sentence)) >= 3:
                report["style_review"].append(i)
                break
    h = hashlib.sha256(json.dumps(terms).encode())
    for path in (before,after):
        h.update(hashlib.sha256(path.read_bytes()).digest())
    report["revision"] = h.hexdigest()
    return report

def review_errors(root, plan):
    if "revisions" not in plan:
        return ["Missing revision mapping"] if plan.get("mode") == "revision" else []
    outputs = set(plan.get("documents",[]) + plan.get("texts",[]))
    revisions = plan["revisions"]
    if not revisions or set(revisions)!=outputs:
        return ["Map every edited output to its original in a revision-only plan"]
    errors = []
    for name, spec in revisions.items():
        result = audit(root/spec["before"],root/name,spec.get("terms",[]))
        if spec.get("revision") != result["revision"]:
            errors.append("Missing or stale revision review")
        for change in result["changes"]:
            note = spec.get("decisions",{}).get(change["id"],{})
            if note.get("status") not in ("equivalent","authorized") or not note.get("basis","").strip():
                errors.append("Unresolved change " + change["id"])
    return errors

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("--terms",type=Path,help="Private JSON array of exact terms")
    args = parser.parse_args()
    terms = json.loads(args.terms.read_text("utf-8-sig")) if args.terms else []
    result = audit(args.before,args.after,terms)
    print(json.dumps(result,indent=2))
    if result["changes"]:
        raise SystemExit(1)
