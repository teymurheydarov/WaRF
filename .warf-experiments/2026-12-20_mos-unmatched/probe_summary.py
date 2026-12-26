"""Probe summary (README.md "Probe"): the screen's outcomes and speed, and how the first N clean changes compare with
the 1,000 test defects and the 1,000 matched clean changes in size, file type and date. Descriptive only: no Jev
answer is read.

    python probe_summary.py N      # writes probe_summary.log
"""
import collections
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "big-test"))
from common import added, ftype  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s)


def auc(P, N):
    return sum((a > b) + 0.5 * (a == b) for a in P for b in N) / (len(P) * len(N))


def main(n):
    n = int(n)
    scr = [json.loads(l) for l in (HERE / "screened.jsonl").open(encoding="utf-8")]
    new = [json.loads(l) for l in (HERE / "clean_items.jsonl").open(encoding="utf-8")][:n]
    upto = next(i for i, r in enumerate(scr) if r.get("id") == new[-1]["id"]) + 1
    first = scr[:upto]
    c = collections.Counter(r["outcome"] for r in first)
    say(f"screened {len(first)} pairs to reach {n} clean: " + ", ".join(f"{k} {v}" for k, v in c.most_common())
        + f"; pass rate {c['clean'] / len(first):.2f}")
    sec = [r["seconds"] for r in first]
    say(f"seconds per pair (one thread): mean {statistics.mean(sec):.1f}, median {statistics.median(sec):.1f}, "
        f"max {max(sec):.1f}")
    items = [json.loads(l) for l in (EXP / "big-blender" / "items.jsonl").open(encoding="utf-8")]
    groups = {"defective": [x for x in items if x["kind"] == "defective"],
              "matched clean": [x for x in items if x["kind"] == "clean"], f"new clean ({n})": new}
    A = {k: [added(x["code"]) for x in v] for k, v in groups.items()}
    for k, v in groups.items():
        t = collections.Counter(ftype(x["file"]) for x in v)
        yrs = sorted(int(x["date"][:4]) for x in v)
        say(f"{k:<16} n {len(v):>4}: added lines median {statistics.median(A[k]):>4}, share with at most 3 "
            f"{sum(a <= 3 for a in A[k]) / len(v):.2f}; types " + ", ".join(f"{t_} {t[t_] / len(v):.2f}"
                                                                         for t_ in ("source", "header", "test"))
            + f"; year median {yrs[len(yrs) // 2]}, quartiles {yrs[len(yrs) // 4]}-{yrs[3 * len(yrs) // 4]}")
    say(f"AUC of added lines, defective vs matched clean: {auc(A['defective'], A['matched clean']):.3f}")
    say(f"AUC of added lines, defective vs new clean:     {auc(A['defective'], A[f'new clean ({n})']):.3f}")
    (HERE / "probe_summary.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
