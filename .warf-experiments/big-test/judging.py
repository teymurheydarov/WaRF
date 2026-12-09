"""Helpers for judging the large test's sets (README.md "The sets", judges). No model calls.

    python judging.py status                   # per project: candidates mined, batches written/answered, confirmed
    python judging.py brief <name> <J> <k>     # the project's judge brief with {J}, {k}, {n} filled in for batch J_k
    python judging.py check <name> <J> <k>     # does judgements/J_k.jsonl answer every candidate of the batch once?"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
NAMES = ("cataclysm", "blender", "krita")


def batch_bases(folder, J, k):
    f = folder / "judge_inputs" / f"{J}_{k:02d}.md"
    return [l[len("## base: "):].strip() for l in f.open(encoding="utf-8") if l.startswith("## base: ")]


def brief(name, J, k):
    folder = EXP / f"big-{name}"
    n = len(batch_bases(folder, J, k))
    text = (folder / "judge_agent_brief.md").read_text(encoding="utf-8")
    body = text.split("\n", 3)[3] if text.startswith("# ") else text     # drop the title and the placeholder note
    return body.replace("{J}", J).replace("{k}", f"{k:02d}").replace("{n}", str(n)).strip()


def check(name, J, k):
    folder = EXP / f"big-{name}"
    want = batch_bases(folder, J, k)
    f = folder / "judgements" / f"{J}_{k:02d}.jsonl"
    if not f.exists():
        return f"{name} {J}_{k:02d}: no judgements file"
    got, bad = [], 0
    for l in f.open(encoding="utf-8"):
        if l.strip():
            try:
                r = json.loads(l)
            except json.JSONDecodeError:
                bad += 1; continue
            if r.get("judge") != J or r.get("introduced") not in ("yes", "no", "unsure"):
                bad += 1
            got.append(r.get("base"))
    ok = sorted(got) == sorted(want) and not bad
    yes = sum(1 for l in f.open(encoding="utf-8") if l.strip() and '"introduced": "yes"' in l.replace("'", '"'))
    return (f"{name} {J}_{k:02d}: {'OK' if ok else 'NOT OK'} ({len(got)} lines for {len(want)} candidates, {bad} bad, "
            f"missing {len(set(want) - set(got))}, extra {len(set(got) - set(want))}; yes {yes})")


def status():
    for name in NAMES:
        folder = EXP / f"big-{name}"
        stream = folder / "candidates_stream.jsonl"
        mined = sum(1 for _ in stream.open(encoding="utf-8")) if stream.exists() else 0
        inp = sorted((folder / "judge_inputs").glob("*.md")) if (folder / "judge_inputs").exists() else []
        out = sorted((folder / "judgements").glob("*.jsonl")) if (folder / "judgements").exists() else []
        v = {}
        for f in out:
            for l in f.open(encoding="utf-8"):
                try:
                    r = json.loads(l)
                    v[(r["judge"], r["base"])] = r["introduced"]
                except (json.JSONDecodeError, KeyError):
                    pass
        both = sum(1 for (j, b), x in v.items() if j == "B" and x == "yes" and v.get(("A", b)) == "yes")
        print(f"{name:<10} mined {mined:5d}; batches written {len(inp):3d}, answered {len(out):3d}; "
              f"A verdicts {sum(1 for j, _ in v if j == 'A'):5d} (yes {sum(1 for (j, _), x in v.items() if j == 'A' and x == 'yes')}), "
              f"B {sum(1 for j, _ in v if j == 'B')}, confirmed {both}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "status":
        status()
    elif cmd == "brief":
        print(brief(sys.argv[2], sys.argv[3], int(sys.argv[4])))
    elif cmd == "check":
        print(check(sys.argv[2], sys.argv[3], int(sys.argv[4])))
