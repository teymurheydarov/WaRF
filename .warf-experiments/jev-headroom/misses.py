"""PANEL3's misses on RocksDB, DuckDB and PPSSPP (stored answers, no calls; WaRF logodds, 10-fold, rep 0):
  1. build breaks: defects whose judge descriptions use build-break wording (compile, build, link, -Werror,
     warning, unused variable, sign-compare, override), their catch rate, and their share of all misses;
  2. separation by tercile of added lines (both classes are matched on added lines, so each tercile holds both);
  3. twelve confident misses per project (PANEL3 approves with margin >= 2), seeded sample, first judge sentence;
  4. the class that explicit alternatives as LOCATE options would target: diff-visible defects described as one
     thing used in place of another ("instead of", "rather than", "wrong variable/index/operator/...", inverted,
     off by one, swapped), and how many of them PANEL3 misses (an upper bound on what catching them could add).

    python misses.py      # writes misses.log"""
import ast
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import headroom as H  # noqa: E402

out = []


def say(s=""):
    out.append(s); print(s, flush=True)


ALT = re.compile(r"\binstead of\b|\brather than\b|\bwrong (?:variable|index|operator|sign|field|argument|parameter|"
                 r"condition|comparison)|\binverted\b|\boff[- ]by[- ]one\b|\bswapp", re.I)
BUILD = re.compile(r"compil|does not build|fails? to build|build (?:break|fail)|link(?:er)? error|undefined reference|"
                   r"unresolved|-Werror|/WX|warning|unused variable|sign-compare|override", re.I)


def desc(it):
    d = it.get("defect")
    if isinstance(d, str):
        try:
            d = ast.literal_eval(d)
        except (ValueError, SyntaxError):
            d = [d]
    return list(d or [])


def added(code):
    return sum(1 for l in code.split("\n") if l.startswith("+") and not l.startswith("+++"))


def main():
    for name, D in H.PROJ.items():
        margin, _ = H.panel3_pred(D)
        P = [i for i in D["ids"] if D["Y"][i] == -1]
        b = [i for i in P if BUILD.search(" ".join(desc(D["items"][i])))]
        nb = [i for i in P if i not in set(b)]
        mb = [i for i in b if margin[i] >= 0]; mnb = [i for i in nb if margin[i] >= 0]
        say(f"\n=== {name}")
        say(f"  build-break wording in {len(b)} of {len(P)} defects; PANEL3 misses {len(mb)} of them "
            f"({100 * len(mb) / len(b):.0f}%), and {len(mnb)} of the other {len(nb)} ({100 * len(mnb) / len(nb):.0f}%); "
            f"build breaks are {100 * len(mb) / (len(mb) + len(mnb)):.0f}% of all misses")
        a = {i: added(D["items"][i]["code"]) for i in D["ids"]}
        order = sorted(D["ids"], key=lambda i: a[i])
        row = []
        for k in range(3):
            sub = order[k * len(order) // 3:(k + 1) * len(order) // 3]
            Ps = [i for i in sub if D["Y"][i] == -1]; Ns = [i for i in sub if D["Y"][i] == 1]
            ba = (sum(margin[i] < 0 for i in Ps) / len(Ps) + sum(margin[i] >= 0 for i in Ns) / len(Ns)) / 2
            row.append(f"added {a[sub[0]]}-{a[sub[-1]]}: AUC {H.auc({i: -margin[i] for i in sub}, Ps, Ns):.3f}, "
                       f"BA {100 * ba:.1f}%")
        say("  by added lines: " + " | ".join(row))
        conf = sorted([i for i in P if margin[i] >= 2])
        say(f"  {len(conf)} defects approved with margin >= 2; a seeded sample of 12:")
        for i in random.Random(7).sample(conf, min(12, len(conf))):
            it = D["items"][i]
            say(f"  - [{it.get('visible')}] {it['file']} (+{a[i]} lines, margin {margin[i]:.1f}): {desc(it)[0][:230]}")

        v = [i for i in P if D["items"][i].get("visible") == "diff" and ALT.search(" ".join(desc(D["items"][i])))]
        mv = [i for i in v if margin[i] >= 0]
        say(f"  'X instead of Y' kind, visible from the diff: {len(v)} defects, PANEL3 misses {len(mv)} "
            f"({100 * len(mv) / (len(mb) + len(mnb)):.0f}% of its misses); catching all of them: +{100 * len(mv) / 800:.1f} points")

    (HERE / "misses.log").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
