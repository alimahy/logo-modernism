"""The operator's eyes and memory. Run every cycle:  python tools/crew_state.py
Reads shapes/shapes.js, reviews/*.json, reviews/user-notes.md, RESEARCH.md and keeps reviews/operator.json.
TWO-STRIKE RULE (user, 2026-12-06): if something comes back twice without a change or a finding, go to the next.
 - mark: a re-review that returns "fix" again with no better score is a strike; 2 strikes -> PARKED (shown to the user as
   "needs your eye", never sent to the fixer again unless the user says so or the spec changes by hand).
 - research: 2 consecutive findings the coach rejected -> tell the researcher to switch topic family.
 - builder: 2 consecutive runs that built nothing -> move to the next spread.  (the caller reports builder results with
   `python tools/crew_state.py builder built|nothing`)"""
import json, glob, os, re, sys, time
root = os.path.join(os.path.dirname(__file__), ".."); J = lambda *a: os.path.join(root, *a)
sp = J("reviews", "operator.json")
st = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {"marks": {}, "builder_empty": 0, "log": []}
def note(msg): st["log"] = (st["log"] + [time.strftime("%H:%M ") + msg])[-40:]
if len(sys.argv) > 2 and sys.argv[1] == "builder":
    st["builder_empty"] = 0 if sys.argv[2] == "built" else st.get("builder_empty", 0) + 1
    note("builder " + sys.argv[2])
if len(sys.argv) > 2 and sys.argv[1] == "unpark":
    m = st["marks"].get(sys.argv[2]);  m and m.update(strikes=0, parked=False); note("unparked " + sys.argv[2])
s = open(J("shapes", "shapes.js"), encoding="utf-8").read(); shapes = json.loads(s[s.index("["):s.rindex(";")])
def primary(sc):          # one "bigger is better" number from whatever the verifier reported
    if not isinstance(sc, dict): return None
    for k, sign in (("edge_pct", -1), ("chamfer", -1), ("iou", 1)):
        if isinstance(sc.get(k), (int, float)): return sign * sc[k]
    return None
out = {"to_review": [], "to_fix": [], "parked": [], "passed": [], "confirmed": []}
for sh in shapes:
    i = sh["id"]
    if sh["status"] == "confirmed": out["confirmed"].append(i); continue
    m = st["marks"].setdefault(i, {"strikes": 0, "parked": False, "last_verdict": None, "last_score": None, "seen": 0})
    rp = J("reviews", i + ".json")
    if not os.path.exists(rp): out["to_review"].append(i); continue
    r = json.load(open(rp, encoding="utf-8")); v = r.get("verdict"); mt = os.path.getmtime(rp); sc = primary(r.get("scores"))
    if mt > m["seen"] + 1:                                   # the review file changed since last cycle
        if v == "fix" and m["last_verdict"] == "fixed-awaiting-review":      # came back from a re-review still failing
            better = sc is not None and m["last_score"] is not None and sc > m["last_score"] + 0.02 * abs(m["last_score"])
            m["strikes"] = 0 if better else m["strikes"] + 1
            note(f"{i} re-review: fix again, {'improved' if better else 'no improvement'} -> strikes {m['strikes']}")
            if m["strikes"] >= 2: m["parked"] = True; note(f"{i} PARKED after two rounds without progress")
        if v == "pass": m["strikes"] = 0; m["parked"] = False; note(f"{i} passed")
        if v in ("fix", "pass") and sc is not None: m["last_score"] = sc
        m["last_verdict"] = v; m["seen"] = mt
    spec_newer = os.path.getmtime(J("shapes", "p%s" % i[1:4], i + ".json")) > mt + 1 if os.path.exists(J("shapes", "p%s" % i[1:4], i + ".json")) else False
    if m["parked"]: out["parked"].append(i)
    elif v == "pass" and not spec_newer: out["passed"].append(i)
    elif v == "fixed-awaiting-review" or (v == "pass" and spec_newer): out["to_review"].append(i)
    elif v == "fix": out["to_fix"].append(i)
un = J("reviews", "user-notes.md"); out["open_user_notes"] = len(re.findall(r"(?m)^- \[ \]", open(un, encoding="utf-8").read())) if os.path.exists(un) else 0
heads = re.findall(r"(?m)^## (\d+)\..*$", open(J("RESEARCH.md"), encoding="utf-8").read()) if os.path.exists(J("RESEARCH.md")) else []
titles = re.findall(r"(?m)^## .*$", open(J("RESEARCH.md"), encoding="utf-8").read()) if heads else []
stat = [(re.search(r"\[coached:\s*([^\]]*)\]", t) or [None, "new"])[1].strip().lower() for t in titles]
out["research_uncoached"] = [h for h, x in zip(heads, stat) if x == "new"]
done = [x for x in stat if x != "new"]
out["research_switch_family"] = len(done) >= 2 and all("reject" in x for x in done[-2:])
out["builder_next_spread"] = st.get("builder_empty", 0) >= 2
new = [x for x in shapes if not x["id"].startswith("p021")]
out["latest_new_mark"] = new[-1]["id"] if new else None
out["latest_new_mark_state"] = ("confirmed" if new and new[-1]["status"] == "confirmed" else "passed" if new and new[-1]["id"] in out["passed"] else "parked" if new and new[-1]["id"] in out["parked"] else "in progress") if new else "none yet"
out["recent"] = st["log"][-6:]
json.dump(st, open(sp, "w", encoding="utf-8"), indent=1)
print(json.dumps(out, indent=1))
