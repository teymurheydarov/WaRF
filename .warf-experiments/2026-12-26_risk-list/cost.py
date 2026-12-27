"""What a range costs on the recommended panel: WaRF builds its requests, they are counted and not sent. No model call.

    python cost.py REPO [REPO ...]      # Python 3.14 with numpy; cost.log

The tokens per character come from the ten paid reviews of the live test. Applied to the last 100 changes of each repository named
(local git only). Limit and price of jev-1.16: OpenRouter's list of its endpoints, read on 2026-12-26 (262,144 tokens per request,
$0.021 per million input tokens with a discount of 50%)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE, out, PRICE, LIMIT = Path(__file__).resolve().parent, [], 0.021e-6, 262_144
home = Path(tempfile.mkdtemp(prefix="warf-cost-"))
os.environ.update(WARF_HOME=str(home), WARF_NO_BROWSER="1", TYPESAFE_API_KEY="none", TYPESAFE_BASE_URL="http://127.0.0.1:9")
(home / "profiles").mkdir()
shutil.copy(HERE.parent / "2026-12-25_jev-1.16" / "panel116_rdb.json", home / "profiles" / "default.json")
sys.path.insert(0, str(HERE.parents[1]))
from warf import cli, vcs  # noqa: E402
from warf.context_extractor import enrich_patch  # noqa: E402
from warf.orchestrator import run_review  # noqa: E402
from warf.providers import SystemOneProvider  # noqa: E402

requests: list[int] = []                                 # characters of each request


def counted(self, request, timeout):
    """In place of the call: note the size, and answer every question without a preference, so that no seat is left out."""
    body = json.loads(request.data)
    requests.append(len(body["state"]) + sum(len(q["instructions"]) + sum(len(k) + len(v) for k, v in q["criteria"].items()) for q in body["questions"].values()))
    return {"model": "jev-1.16", "usage": {}, "answers": {
        i: {"choice": next(iter(q["criteria"])), "probabilities": dict.fromkeys(q["criteria"], 1 / len(q["criteria"]))} for i, q in body["questions"].items()}}


SystemOneProvider._post = counted


def say(s=""):
    out.append(s); print(s, flush=True)


def sizes(code):
    """Characters of each request that a review of this input sends."""
    requests.clear()
    run_review(code, "LOGIC", home / "profiles" / "default.json", verbose=False, input_label="Patch under review (unified diff)")
    return list(requests)


def last_changes(repo, revisions, n=None):
    """(commit, file, input as the seats get it) of the newest n changes of a range."""
    found = []
    for commit in reversed(vcs.range_commits(repo, revisions)):
        found += [(commit, f, enrich_patch(repo, commit, f, p)) for f, p in cli._parse_diff(vcs.get_diff(repo, commit, 30)) if Path(f).suffix in cli.SUPPORTED_EXTENSIONS]
        if n and len(found) >= n:
            return found[:n]
    return found


paid = {s["artifact"]: s["total_tokens_in"] for s in map(json.loads, (HERE / "live_sessions.jsonl").open(encoding="utf-8"))}
live = {f"{c}:{f}": sizes(code) for c, f, code in last_changes(str(HERE.parents[1]), "f811077..dde8686b")}
assert set(live) == set(paid) and len(paid) == 10
A = np.array([[len(live[k]), sum(live[k])] for k in paid], float); y = np.array(list(paid.values()), float)
(a, b), *_ = np.linalg.lstsq(A / y[:, None], np.ones(len(y)), rcond=None)              # least relative error
say(f"ten paid reviews: {sum(map(len, live.values()))} requests, {sum(paid.values()):,} tokens, ${sum(paid.values()) * PRICE:.4f}")
say(f"tokens of a request = {a:.0f} + {1000 * b:.0f} per 1,000 characters; per review off by at most {100 * max(abs(A @ [a, b] - y) / y):.0f}%")
for repo in sys.argv[1:]:
    head = subprocess.run(["git", "-C", repo, "rev-list", "--max-count=400", "HEAD"], capture_output=True, text=True, check=True).stdout.split()
    got = last_changes(repo, f"{head[-1]}..HEAD", 100)
    all_sizes = [sizes(code) for *_, code in got]
    cost = sorted(((sum(a + b * n for n in s) * PRICE, len(s), max(s, default=0)) for s in all_sizes), reverse=True)
    total = sum(c for c, *_ in cost)
    say(f"\n{Path(repo).name}, the last {len(got)} changes, in {len({c for c, *_ in got})} commits: {sum(n for _, n, _ in cost)} requests, ${total:.2f}")
    say(f"   median change ${np.median([c for c, *_ in cost]):.5f}; the four most expensive are {100 * sum(c for c, *_ in cost[:4]) / total:.0f}% of the cost, the other {len(cost) - 4} cost ${sum(c for c, *_ in cost[4:]):.2f}")
    for c, n, m in cost[:4]:
        say(f"   ${c:.2f}: {n} requests, the largest about {a + b * m:,.0f} tokens ({'fits' if a + b * m <= LIMIT else 'TOO LONG for'} the limit of {LIMIT:,})")
    big = [c for (c, *_), z in zip(got, all_sizes) if sum(a + b * n for n in z) * PRICE > 0.05]
    if big:                                              # the range that starts after the newest commit with so large a change
        recent = [sizes(code) for *_, code in last_changes(repo, f"{big[0]}..HEAD")]
        say(f"   {big[0][:8]}..HEAD, all after the newest of these: {len(recent)} changes, {sum(map(len, recent))} requests, ${sum(a + b * n for s in recent for n in s) * PRICE:.3f}")
    names = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", "log", "--no-merges", "--format=%x00", "--name-only", "HEAD"],
                           capture_output=True, encoding="utf-8", errors="replace", check=True).stdout.split("\0")[1:]
    touched = [k for k in (sum(Path(f).suffix in cli.SUPPORTED_EXTENSIONS for f in c.split("\n")) for c in names) if k]
    say(f"   of all {len(names):,} commits (merges left out) {len(touched):,} touch a source file, {touched.count(1):,} of these only one ({100 * touched.count(1) / len(touched):.0f}%)")
(HERE / "cost.log").write_text("\n".join(out) + "\n", encoding="utf-8")
