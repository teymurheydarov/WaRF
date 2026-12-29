"""Would today's WaRF send the same requests as the frozen copy that the test uses? No call.

    python same_today.py frozen FILE      # the 660 jobs of the probe with the frozen copy: inputs and hashes of the requests -> FILE
    python same_today.py today FILE       # the same inputs through the working folder's WaRF, compared with FILE"""
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
mode, file = sys.argv[1], Path(sys.argv[2])


def hashes(sent):
    return sorted(hashlib.sha256(json.dumps(q, sort_keys=True).encode()).hexdigest() for q in sent)


if mode == "frozen":
    import run_alone as A
    sent, rows = A.capture(), []
    for form, p, it, context, panel in A.queues()[0]:
        sent.clear(); A.R.review(it, context, panel)
        rows.append({"code": it["code"], "domain": it["domain"], "context": context, "panel": str(panel), "label": A.R.RP.RJ.INPUT_LABEL, "sent": hashes(sent)})
    file.write_text(json.dumps(rows), encoding="utf-8")
    print(f"{len(rows)} reviews, {sum(len(r['sent']) for r in rows)} requests with the frozen copy")
else:
    os.environ["WARF_HOME"] = tempfile.mkdtemp(prefix="warf-today-")
    sys.path.insert(0, str(HERE.parent.parent))
    import warf.providers as WP
    from warf.orchestrator import run_review
    assert Path(WP.__file__).resolve().is_relative_to(HERE.parent.parent / "warf")
    sent, same, empty = [], 0, Path(tempfile.mkdtemp()) / "empty.jsonl"

    def fake(self, request, timeout):
        q = json.loads(request.data); sent.append(q)
        return {"model": q["model"], "usage": {}, "answers": {i: {"choice": list(x["criteria"])[0], "probabilities": {
            k: 1 / len(x["criteria"]) for k in x["criteria"]}} for i, x in q["questions"].items()}}
    WP.SystemOneProvider._post = fake
    rows = json.loads(file.read_text(encoding="utf-8"))
    for r in rows:
        sent.clear()
        run_review(r["code"], r["domain"], Path(r["panel"]), verbose=False, input_label=r["label"], context=r["context"], aggregate="logodds",
                   log_path=empty, no_early_stop=True)
        same += hashes(sent) == r["sent"]
    print(f"today's WaRF sends the same requests for {same} of {len(rows)} reviews")
    if same != len(rows):
        raise SystemExit(1)
