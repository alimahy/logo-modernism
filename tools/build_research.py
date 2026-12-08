"""RESEARCH.md + METHOD.md -> research/research.js, so research.html works by double-click (no server).
Run after every change to either file:  python tools/build_research.py"""
import re, json, os, time
root = os.path.join(os.path.dirname(__file__), "..")
rd = lambda n: open(os.path.join(root, n), encoding="utf-8").read() if os.path.exists(os.path.join(root, n)) else ""
blocks = []
for raw in re.split(r"(?m)^## ", rd("RESEARCH.md"))[1:]:
    head, _, body = raw.partition("\n")
    m = re.match(r"\s*(\d+)\.\s*(.*?)\s*(?:\(([^()]*\d{4}[^()]*)\))?\s*(?:\[coached:\s*([^\]]*)\])?\s*$", head)
    num, title, when, coached = (m.groups() if m else ("", head.strip(), "", None))
    secs, cur = [], None
    for line in body.split("\n"):
        k = re.match(r"^- (Sources|Finding|Applies here|Test|Result|Confidence)(?:\s*\([^)]*\))?:\s*(.*)$", line)
        if k: cur = [k.group(1), [k.group(2)] if k.group(2) else []]; secs.append(cur)
        elif cur is not None: cur[1].append(line)
        elif line.strip(): cur = ["Notes", [line]]; secs.append(cur)
    blocks.append({"n": num, "title": title, "when": when or "", "status": (coached or "new").strip(),
                   "sections": [{"k": k, "text": "\n".join(v).strip("\n")} for k, v in secs]})
out = {"built": time.strftime("%Y-%m-%d %H:%M"), "blocks": blocks, "method": rd("METHOD.md")}
os.makedirs(os.path.join(root, "research"), exist_ok=True)
open(os.path.join(root, "research", "research.js"), "w", encoding="utf-8").write("window.RESEARCH = " + json.dumps(out, ensure_ascii=False) + ";\n")
print("research page data:", len(blocks), "findings;", [b["n"] + ":" + b["status"] for b in blocks])
