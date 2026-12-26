"""Do H's rescues on the floor include changes whose stored label is wrong? (added after overlap.py, post hoc)

The label audit (../2026-12-06_label-audit) had two auditors judge 50 changes per class where every Jev seat is wrong
(ERR) and 50 where every Jev seat is right (REF). A clean label both auditors overturn is a real defect: there H's
APPROVE counts as right on the stored label but is a miss.

    python label_check.py      # writes label_check.log here
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
AUD = EXP / "2026-12-06_label-audit"
KIND = {"clean": "change", "defective": "fix"}
EXPECTED = {"clean": "yes", "defective": "no"}    # an auditor's `introduced` that overturns the stored label
out = []


def say(s=""):
    out.append(s); print(s, flush=True)


H = {}
for l in (EXP / "2026-12-08_haiku-vs-jev" / "haiku_answers.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    H[r["id"]] = r["vote"] == "REJECT"
rows = [json.loads(l) for l in (AUD / "sample.jsonl").open(encoding="utf-8")]
V = {}
for f in (AUD / "verdicts").glob("*.jsonl"):
    J, batch = f.stem.split("_", 1)
    for l in f.open(encoding="utf-8"):
        v = json.loads(l)
        V[(J, batch, v["base"])] = v["introduced"]


def status(cls, introduced):
    return "unsure" if introduced == "unsure" else ("wrong" if introduced == EXPECTED[cls] else "right")


say("Stored label per both auditors (WRONG = both overturn it, RIGHT = both keep it, else DISPUTED), "
    "and H's vote; 'H right' is on the stored label")
for cls in ("clean", "defective"):
    for grp in ("ERR", "REF"):
        R = [r for r in rows if r["class"] == cls and r["group"] == grp]
        tab = {}
        for r in R:
            sa = status(cls, V[("A", r["batch"], r["base"])]); sb = status(cls, V[("B", r["batch"], r["base"])])
            comb = "WRONG" if sa == sb == "wrong" else "RIGHT" if sa == sb == "right" else "DISPUTED"
            h_right = H[r["id"]] == (cls == "defective")
            tab.setdefault(comb, [0, 0])[0 if h_right else 1] += 1
        say(f"  {cls:<9} {grp} ({len(R)}): " + "; ".join(
            f"{k} {v[0] + v[1]}: H right {v[0]}, H wrong {v[1]}" for k, v in sorted(tab.items())))
(HERE / "label_check.log").write_text("\n".join(out) + "\n", encoding="utf-8")
