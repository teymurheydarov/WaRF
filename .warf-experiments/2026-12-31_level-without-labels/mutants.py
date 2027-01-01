"""Break the change one way at a time in a copy of WaRF: does tools/test_logodds.py fail each time? Nothing in the repository changes.

    python mutants.py        # mutants.log, a few seconds; the interpreter WaRF runs on"""
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ENGINE, CAL, ORCH, LOG = "warf/engine.py", "warf/calibration.py", "warf/orchestrator.py", "warf/logger.py"
USE = "confidence = unlabelled_confidence(mean, decision, domain)"
MUTANTS = [
    ("HIGH measured from τ", ENGINE, "if sprt_boundary(mean) is None else Confidence.HIGH", "if sprt_boundary(margin) is None else Confidence.HIGH"),
    ("LOW measured from 0", ENGINE, "margin = mean - logodds_tau(domain)", "margin = mean"),
    ("a mean against the verdict is not LOW", ENGINE, " or (margin >= 0) != (decision is Decision.APPROVE):\n        return Confidence.LOW", ":\n        return Confidence.LOW"),
    ("LOW only against the verdict", ENGINE, "if abs(margin) < LOGODDS_MARGIN or (margin >= 0) !=", "if (margin >= 0) !="),
    ("every version counts", ORCH, "MEASURED_VERSION.fullmatch(v.model)", "v.model"),
    ("a version that begins alike counts", ORCH, "MEASURED_VERSION.fullmatch(v.model)", "MEASURED_VERSION.match(v.model)"),
    ("the version behind jev-latest does not count", CAL, r'r"(typesafe/)?jev-1\.16(-\d+)?"', r'r"jev-1\.16"'),
    ("only the first seat's version is looked at", ORCH, "MEASURED_VERSION.fullmatch(v.model)", "MEASURED_VERSION.fullmatch(votes_so_far[0].model)"),
    ("a whole file counts", ORCH, "bool(mark_added_lines(code)[1])", "True"),
    ("a pure deletion counts", ORCH, "bool(mark_added_lines(code)[1])", '"@@" in code'),
    ("the commit's other files next to the change count", ORCH, "commit_context is None and bool(", "bool("),
    ("a seat shown other evidence counts", ORCH, "\n                                         and not v.evidence_source for v", " for v"),
    ("only the first seat's evidence is looked at", ORCH, "and not v.evidence_source for v", "and not votes_so_far[0].evidence_source for v"),
    ("a calibrated seat counts", ORCH, 'v.calibration == "capped" and MEASURED', "v.p_reject is not None and MEASURED"),
    ("one uncalibrated seat is enough", ORCH, 'not all(v.calibration == "capped"', 'not any(v.calibration == "capped"'),
    ("the review stops before every seat has answered", ORCH, "if complete and not by_mean else None", "if complete else None"),
    ("the stop is off for good after one seat that counts", ORCH, " and all(_will_count(p, votes_so_far) for p in to_ask)", ""),
    ("only the last seat to come is looked at", ORCH, "for p in to_ask)", "for p in to_ask[-1:])"),
    ("the seats to come are not looked at with --no-early-stop", ORCH, "and all(_will_count(p, votes_so_far) for p in to_ask)", "and (no_early_stop or all(_will_count(p, votes_so_far) for p in to_ask))"),
    ("a seat to come counts on any version", ORCH, "MEASURED_VERSION.fullmatch(model) is not None and not seat.evidence", "not seat.evidence"),
    ("a seat to come counts with other evidence", ORCH, " and not seat.evidence\n", "\n"),
    ("a seat to come counts though calibrated", ORCH, "\n                and not labelled.is_calibrated(seat, prov, model))", ")"),
    ("a calibrated seat to come is looked up under the alias", ORCH, "labelled.is_calibrated(seat, prov, model)", "labelled.is_calibrated(seat, prov, name)"),
    ("the version that answered in this review is not used", ORCH, "next((v.model for v in votes_so_far if (v.provider, v.asked_model) == (prov, name)),\n                     labelled.expected_model(prov, name))", "labelled.expected_model(prov, name)"),
    ("the version in the log is not used", ORCH, "labelled.expected_model(prov, name))\n        return", "name)\n        return"),
    ("no mean with --no-early-stop", ORCH, "mean = _unlabelled_mean(votes)\n", "mean = None if no_early_stop else _unlabelled_mean(votes)\n"),
    ("no mean in learned mode", ORCH, "mean = _unlabelled_mean(votes)\n", "mean = None if learned_mode else _unlabelled_mean(votes)\n"),
    ("no mean when a seat has timed out", ORCH, "mean = _unlabelled_mean(votes)\n", "mean = _unlabelled_mean(votes) if len(votes) == len(profiles) else None\n"),
    ("no mean when a text agent has timed out", ORCH, "mean = _unlabelled_mean(votes)\n", "mean = None if any(p.provider == 'claude_cli' for p in profiles) else _unlabelled_mean(votes)\n"),
    ("a seat that has timed out counts as one to come", ORCH, "votes + [record], profiles[i + 1:])", "votes + [record], [p for p in profiles if p.name not in {v.agent_name for v in votes + [record]}])"),
    ("LOW below 0.60, not ln 2", ENGINE, "if abs(margin) < LOGODDS_MARGIN or (margin >= 0) !=", "if abs(margin) < 0.60 or (margin >= 0) !="),
    ("HIGH from +2.80 and -2.20", ENGINE, "if sprt_boundary(mean) is None else Confidence.HIGH", "if -2.20 < mean < 2.80 else Confidence.HIGH"),
    ("sprt_fired for every HIGH", LOG, ' == "HIGH" and result.mean_logodds is None,', ' == "HIGH",'),
    ("sprt_fired never in vote mode", LOG, ' == "HIGH" and result.mean_logodds is None,', ' == "HIGH" and result.mean_logodds is None and result.aggregate != "vote",'),
    ("the mean of the capped evidence", ORCH, "sum(approve_logodds(v.p_reject) for v in votes_so_far)", "sum(v.evidence for v in votes_so_far)"),
    ("seats weigh by ω in the mean", ORCH, "sum(approve_logodds(v.p_reject) for v in votes_so_far) / len(votes_so_far)", "sum(v.omega * approve_logodds(v.p_reject) for v in votes_so_far) / sum(v.omega for v in votes_so_far)"),
    ("a question asked twice counts once", ORCH, "sum(approve_logodds(v.p_reject) for v in votes_so_far) / len(votes_so_far)",
     "(lambda g: sum(sum(x) / len(x) for x in g) / len(g))([[approve_logodds(v.p_reject) for v in votes_so_far if v.question == q] for q in {v.question for v in votes_so_far}])"),
    ("seats whose capped votes are against each other are LOW, as by Λ", ORCH, USE, "confidence = Confidence.LOW if models_disagree(group_means) else unlabelled_confidence(mean, decision, domain)"),
    ("seats whose full log-odds are against each other are LOW", ORCH, USE,
     "confidence = Confidence.LOW if models_disagree({v.agent_name: approve_logodds(v.p_reject) for v in votes}) else unlabelled_confidence(mean, decision, domain)"),
    ("the sum, not the mean", ORCH, "sum(approve_logodds(v.p_reject) for v in votes_so_far) / len(votes_so_far)", "sum(approve_logodds(v.p_reject) for v in votes_so_far)"),
    ("Λ still gives the level", ORCH, USE, "pass"),
    ("the mean gives the verdict too", ORCH, USE, "decision = Decision.APPROVE if mean >= logodds_tau(domain) else Decision.REJECT; " + USE),
    ("the log drops the mean", ORCH, "            mean_logodds=mean,\n", ""),
    ("every logodds record has the field", LOG, "if result.mean_logodds is not None:                   # without labels: what the confidence came from\n            entry[\"mean_logodds\"] = round(result.mean_logodds, 4)",
     "entry[\"mean_logodds\"] = result.mean_logodds and round(result.mean_logodds, 4)"),
]


def tests(tree):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "WARF_NO_BROWSER": "1", "WARF_HOME": tempfile.mkdtemp(prefix="warf-mut-home-")}
    r = subprocess.run([sys.executable, "-B", str(tree / "tools" / "test_logodds.py")], cwd=tree, env=env, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, next((x.strip() for x in r.stdout.splitlines() if "FAIL" in x), (r.stderr.strip().splitlines() or [""])[-1])


def mutant(k, clean):
    name, file, old, new = MUTANTS[k]; tree = clean.parent / f"m{k}"; shutil.copytree(clean, tree); p = tree / file; s = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
    assert s.count(old) == 1, f"{name}: the text to replace stands there {s.count(old)} times"
    s = s.replace(old, new)
    if "learned_mode" in new:                                   # the mode that was asked for, remembered before a fallback changes it
        line = "    labelled = Calibrator(log_path or sessions_path())"; assert s.count(line) == 1; s = s.replace(line, '    learned_mode = aggregate == "learned"\n' + line)
    if "models_disagree" in new:
        s = s.replace("    unlabelled_confidence,\n)", "    unlabelled_confidence, models_disagree,\n)")
    p.write_bytes(s.encode("utf-8")); return (name, *tests(tree))


def main():
    clean = Path(tempfile.mkdtemp(prefix="warf-mutants-level-")) / "clean"; out = []
    for d in ("warf", "tools"):
        shutil.copytree(ROOT / d, clean / d, ignore=shutil.ignore_patterns("__pycache__"))
    code, why = tests(clean); assert code == 0, why
    with ThreadPoolExecutor(6) as pool:
        for name, code, why in pool.map(lambda k: mutant(k, clean), range(len(MUTANTS))):
            out.append(f"  {'caught' if code else 'MISSED'}  {name}" + (f"   <- {why[:150]}" if code else ""))
    out.append(f"{sum('caught' in x[:9] for x in out)} of {len(MUTANTS)} caught; the unchanged copy passes"); print("\n".join(out))
    (HERE / "mutants.log").write_bytes(("\n".join(out) + "\n").encode("utf-8"))


main()
