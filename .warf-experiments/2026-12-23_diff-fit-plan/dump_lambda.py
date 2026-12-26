"""For confidence.py: per change the seats' evidence of the calibrated panel and of the panel without labels, and the
shipped rule's Lambda (fitted on the other two projects). py dump_lambda.py -> lambda.jsonl (Python 3.9, numpy)."""
import json, math
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
ns = {"__file__": str(HERE / "design_checks.py"), "__name__": "design_checks"}
exec((HERE / "design_checks.py").read_text(encoding="utf-8"), ns)
with (HERE / "lambda.jsonl").open("w", encoding="utf-8") as f:
    for p, R in ns["SETS"].items():
        tr = [x for q, Q in ns["SETS"].items() if q != p for x in Q]
        m = ns["run"]("SIZE+TYPE", tr, R)
        for x, v in zip(R, m):
            f.write(json.dumps({"project": p, "id": x["id"], "defective": x["defective"], "added": x["added"],
                                "tau": x["tau"], "r": x["r"], "e": x["e"], "shipped": v + x["tau"]}) + "\n")
