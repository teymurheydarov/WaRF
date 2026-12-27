"""What `warf review-commit A..B` does today, through WaRF's own command line. run_review is a stub: no model call.

    python range_today.py            # Python 3.14 (imports warf); range_today.log"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ["WARF_HOME"], os.environ["WARF_NO_BROWSER"] = tempfile.mkdtemp(prefix="warf-plan-"), "1"
sys.path.insert(0, str(HERE.parent.parent))
from warf import cli  # noqa: E402
from warf.engine import Confidence, Decision  # noqa: E402
from warf.orchestrator import ReviewResult, VoteRecord  # noqa: E402

sent, out = [], []


def stub(code, domain, profiles_path, **kw):
    sent.append(code)
    return ReviewResult(Decision.APPROVE, Confidence.LOW, domain, [VoteRecord(agent_name="S", vote=1, omega=.5, reasoning="stub")], .5)


cli.run_review = stub
for ext in ("cc", "py"):
    repo = tempfile.mkdtemp(prefix="warf-plan-repo-")

    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True, text=True).stdout.strip()

    git("init", "-q"); git("config", "user.email", "somebody@example.invalid"); git("config", "user.name", "Some Body")
    for k, name in enumerate(("base", "one", "two")):
        Path(repo, f"{name}.{ext}").write_text(f"x{k} = {k}\n", encoding="utf-8"); git("add", "."); git("commit", "-qm", f"private message {k}")
    for rev in ("HEAD", "HEAD~2..HEAD"):
        sent.clear(); err = io.StringIO(); sys.argv = ["warf", "review-commit", rev, "--repo", repo, "--json"]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            try:
                cli.main(); code = 0
            except SystemExit as exc:
                code = exc.code
        why = next((x for x in err.getvalue().splitlines() if "Error" in x), "")
        glued = sum("Author: Some Body <somebody@example.invalid>" in c and "private message" in c for c in sent)
        out.append(f".{ext} files, review-commit {rev:<13} exit {code}; reviewed {len(sent)}; inputs with the author, e-mail address and message of another commit: {glued}" + (f"; {why}" if why else ""))
print("\n".join(out)); (HERE / "range_today.log").write_text("\n".join(out) + "\n", encoding="utf-8")
