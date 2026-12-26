"""PANEL3 on Jev 1.16, and a control on the old versions (README.md "Probe"). Prints no vote and no accuracy.

    python run116.py --dry     # no call: captures the requests of the 60 control changes for both versions and compares them
    python run116.py probe     # 600 reviews on 1.16 -> new.jsonl, 60 on the old versions -> old_again.jsonl (resumes)

WaRF's code is the frozen copy of commit cf56059 in frozen/, imported before anything else can load the working folder's."""
import json
import os
import random
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(HERE / "frozen"))
import warf  # noqa: E402
import warf.providers as WP  # noqa: E402
sys.path.insert(0, str(EXP / "2026-12-20_mos-unmatched")); sys.path.insert(0, str(EXP / "jev-history"))
import run_history as RH  # noqa: E402
import run_panel3 as RP  # noqa: E402
os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-116-")     # after the imports: some of them set it
from warf.logger import session_dict  # noqa: E402
from warf.orchestrator import run_review  # noqa: E402
from warf.state import load_profiles, save_profiles  # noqa: E402
for _n, _m in list(sys.modules.items()):
    if _n.split(".")[0] == "warf" and getattr(_m, "__file__", None):
        assert Path(_m.__file__).resolve().is_relative_to(HERE / "frozen"), (_n, _m.__file__)

SRC = {"blender": ("big-blender", "2026-12-20_mos-unmatched", 1000), "krita": ("big-krita", "2026-12-22_mos-krita", 1000),
       "cataclysm": ("big-cataclysm", "2026-12-22_mos-pooled", 1000), "rdb": ("rdb-set", "2026-12-23_shipped-test/rdb", 400),
       "ddb": ("ddb-set", "2026-12-23_shipped-test/ddb", 400), "pp": ("pp-set", "2026-12-23_shipped-test/pp", 400)}
NEW, CAP, SEED = "jev-1.16", 0.35, 20261225
lock, stop, spent, usage = threading.Lock(), threading.Event(), [0.0], {}


def lines(p):
    return [json.loads(l) for l in Path(p).open(encoding="utf-8") if l.strip()]


def say(s):
    print(s, flush=True)


def project(p):
    """(items of the natural mix, context, panel file of the stored run, the same panel on 1.16)."""
    d, c, n = SRC[p]
    items = [x for x in lines(EXP / d / "items.jsonl") if x["kind"] == "defective"] + lines(EXP / c / "clean_items.jsonl")[:n]
    assert len(items) == 2 * n == len({x["id"] for x in items})
    context = RP.RJ.context_of(EXP / d, p) if d.startswith("big-") else RH.SETS[p]()[2]
    old, new = EXP / c / "panel3.json", HERE / f"panel116_{p}.json"
    seats = load_profiles(old, reconcile=False)
    assert [(s.name, s.model) for s in seats] == [("BOUNDARY", "jev-1.13"), ("LOCATE", "jev-1.14"), ("CHECKLIST", "jev-1.14")]
    save_profiles(new, [replace(s, model=NEW) for s in seats])
    return items, context, old, new


def draw(items, p):
    """50 defects and 50 clean changes; the first 5 of each are the control."""
    rnd = random.Random(f"{SEED}{p}")
    a, b = ([x for x in items if (x["kind"] == "defective") == k] for k in (True, False))
    a, b = rnd.sample(a, 50), rnd.sample(b, 50)
    return a + b, a[:5] + b[:5]


def jobs():
    J = []
    for p in SRC:
        items, context, old, new = project(p)
        six, ten = draw(items, p)
        J += [("new", p, it, context, new) for it in six] + [("old", p, it, context, old) for it in ten]
    random.Random(SEED).shuffle(J)
    assert sum(j[0] == "new" for j in J) == 600 and len(J) == 660
    return J


EMPTY = Path(tempfile.mkdtemp()) / "empty.jsonl"


def review(it, context, panel):
    res = run_review(it["code"], it["domain"], panel, verbose=False, input_label=RP.RJ.INPUT_LABEL, context=context,
                     aggregate="logodds", log_path=EMPTY, no_early_stop=True)
    if len(res.votes) != 3 or any(v.vote not in (1, -1) or v.p_reject is None for v in res.votes):
        raise RuntimeError(f"incomplete review: {[(v.agent_name, v.vote, v.p_reject) for v in res.votes]}")
    return res


def dry():
    sent = []

    def fake(self, request, timeout):
        q = json.loads(request.data); sent.append(q)
        return {"model": q["model"], "usage": {}, "answers": {i: {"choice": list(x["criteria"])[0], "probabilities": {
            k: 1 / len(x["criteria"]) for k in x["criteria"]}} for i, x in q["questions"].items()}}
    WP.SystemOneProvider._post = fake
    pairs = {}
    for kind, p, it, context, panel in jobs():
        sent.clear(); review(it, context, panel)
        pairs.setdefault(it["id"], {})[kind] = json.loads(json.dumps(sent))
    both = [v for v in pairs.values() if len(v) == 2]
    same = sum([{**q, "model": ""} for q in v["old"]] == [{**q, "model": ""} for q in v["new"]] for v in both)
    names = {k: sorted({q["model"] for v in pairs.values() for q in v.get(k, [])}) for k in ("old", "new")}
    n = sum(len(v["new"]) for v in pairs.values())
    say(f"{len(pairs)} changes, {n} requests on the new version; models asked {names}")
    say(f"requests of the control changes equal except for the model: {same} of {len(both)}")
    if same != 60 or len(both) != 60 or names != {"old": ["jev-1.13", "jev-1.14"], "new": [NEW]}:
        raise SystemExit("offline check FAILED")
    say("offline check PASS")


def probe():
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    post = WP.SystemOneProvider._post

    def counted(self, request, timeout):
        body = post(self, request, timeout); u = body.get("usage") or {}
        m = json.loads(request.data)["model"]; price = 2.1e-8 if m == NEW else 4.2e-8
        with lock:
            t = usage.setdefault(m, {"requests": 0, "tokens": 0, "billed": 0.0, "without cost": 0})
            t["requests"] += 1; t["tokens"] += int(u.get("input_tokens") or 0)
            cost = u.get("cost")
            if isinstance(cost, (int, float)):
                t["billed"] += cost
            else:
                t["without cost"] += 1; cost = int(u.get("input_tokens") or 0) * price
            spent[0] += cost
            if spent[0] > CAP:
                stop.set()
        return body
    WP.SystemOneProvider._post = counted
    out = {"new": HERE / "new.jsonl", "old": HERE / "old_again.jsonl"}
    done = {k: {x["artifact"] for x in lines(f)} if f.exists() else set() for k, f in out.items()}
    J = [j for j in jobs() if j[2]["id"] not in done[j[0]]]
    say(f"{len(J)} reviews to run"); n, errs = [0], []

    def run(job):
        kind, p, it, context, panel = job
        if stop.is_set():
            return
        try:
            res = review(it, context, panel)
            rec = {**session_dict(res, it["id"]), "artifact": it["id"], "project": p}     # no label in the record
        except Exception as exc:          # noqa: BLE001  (counted; a 402 stops the run; retried on resume)
            with lock:
                errs.append((kind, it["id"])); say(f"  error {kind} {it['id']}: {str(exc)[:200]}")
                if "HTTP 402" in str(exc) or (len(errs) >= 10 and not n[0]):     # no credit, or nothing works
                    stop.set()
            return
        with lock:
            n[0] += 1
            with out[kind].open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n[0] % 100 == 0:
                say(f"  {n[0]} reviews, ${spent[0]:.3f}")
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(run, J))
    say(f"{'STOPPED. ' if stop.is_set() else ''}{n[0]} reviews done, {len(errs)} errors, ${spent[0]:.4f}")
    with (HERE / "usage.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"usage": usage, "spent": spent[0], "errors": errs, "stopped": stop.is_set()}) + "\n")
    say(json.dumps(usage))


if __name__ == "__main__":
    {"--dry": dry, "probe": probe}[sys.argv[1]]()
