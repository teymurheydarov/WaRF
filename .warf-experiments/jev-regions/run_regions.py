"""Jev on the code before and after each change (README.md "Calls"): BOUNDARY's persona on jev-1.13, the verdict
question, each project's context, WaRF's message format with the input label "Code under review".

    python run_regions.py PROJECT [--limit N]      # PROJECT: rdb, ddb or pp; resumes; writes regions_PROJECT.jsonl"""
import argparse
import json
import os
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ.setdefault("WARF_HOME", tempfile.mkdtemp(prefix="warf-regions-"))
HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP.parent)); sys.path.insert(0, str(HERE))
from warf.calibration import p_reject_from_text  # noqa: E402
from warf.providers import get_provider, resolve_model  # noqa: E402
from warf.state import load_profiles  # noqa: E402
from regions import split_regions  # noqa: E402

HEAD = "\n\nDefects found in this project's past changes (from labelled reviews):\n"


def _ctx(rules: Path, profile: Path) -> str:
    return rules.read_text(encoding="utf-8").strip() + HEAD + profile.read_text(encoding="utf-8").strip()


PROJECTS = {   # items and the context each project's seats were shown (README.md "Calls")
    "rdb": (EXP / "rdb-set" / "items.jsonl",
            lambda: _ctx(EXP / "pooled-dev" / "context" / "rocksdb_context.md",
                         EXP / "pooled-dev" / "history" / "defect_profile.md")),
    "ddb": (EXP / "ddb-set" / "items.jsonl",
            lambda: _ctx(EXP / "ddb-set" / "ddb_context.md", EXP / "ddb-set" / "defect_profile.md")),
    "pp": (EXP / "pp-set" / "items.jsonl",
           lambda: _ctx(EXP / "pp-set" / "pp_context.md", EXP / "pp-set" / "defect_profile.md")),
}
INPUT_LABEL = "Code under review"      # WaRF's label for a file (orchestrator._call_agent's default)


def message(domain: str, context: str, code: str) -> str:
    """The user message as orchestrator._call_agent builds it for a decision seat (no commit context)."""
    return f"Domain: {domain}\n\nProject context:\n{context}\n\n{INPUT_LABEL}:\n```\n{code}\n```"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", choices=sorted(PROJECTS))
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if not os.environ.get("TYPESAFE_API_KEY"):
        sys.exit("TYPESAFE_API_KEY is not set")
    items_path, context_of = PROJECTS[a.project]
    context = context_of()
    boundary = {p.name: p for p in load_profiles(EXP / "pooled-dev" / "history" / "profiles" / "uniform.json",
                                                  reconcile=False)}["BOUNDARY"]
    assert boundary.model == "jev-1.13", boundary.model
    model = resolve_model("jev", boundary.model)
    backend = get_provider("jev")
    out = HERE / f"regions_{a.project}.jsonl"
    items = [json.loads(l) for l in items_path.open(encoding="utf-8")]
    if a.limit:
        items = items[:a.limit]
    done = set()
    if out.exists():
        for l in out.open(encoding="utf-8"):
            r = json.loads(l)
            done.add((r["id"], r["region"]))
    jobs = []
    for it in items:
        old, new = split_regions(it["code"])
        for region, code in (("new", new), ("old", old)):
            if code.strip() and (it["id"], region) not in done:
                jobs.append((it, region, code))
    print(f"{a.project}: {len(jobs)} calls to make ({len(done)} done)", flush=True)
    lock, tokens, errs, n = threading.Lock(), [0], [0], [0]

    def call(job):
        it, region, code = job
        try:
            c = backend.complete(system=boundary.persona, user=message(it["domain"], context, code), model=model)
        except Exception as exc:          # noqa: BLE001  (reported and counted; retried on resume)
            with lock:
                errs[0] += 1; print(f"  error {it['id']} {region}: {str(exc)[:200]}", flush=True)
            return
        p = p_reject_from_text(c.text)
        if p is None:
            with lock:
                errs[0] += 1; print(f"  unreadable {it['id']} {region}: {c.text[:200]}", flush=True)
            return
        rec = {"id": it["id"], "region": region, "p_reject": p, "text": c.text, "tokens_in": c.tokens_in,
               "chars": len(code)}
        with lock:
            tokens[0] += c.tokens_in; n[0] += 1
            with out.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if n[0] % 200 == 0:
                print(f"  {n[0]}/{len(jobs)}  input tokens {tokens[0]}", flush=True)

    with ThreadPoolExecutor(6) as ex:
        list(ex.map(call, jobs))
    print(f"done: {n[0]} calls, input tokens {tokens[0]} (about ${tokens[0] * 4.2e-8:.2f}), errors {errs[0]}",
          flush=True)


if __name__ == "__main__":
    main()
