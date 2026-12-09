"""Shared definitions of the large test (README.md)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
sys.path.insert(0, str(EXP / "rdb-set")); sys.path.insert(0, str(EXP / "kpx-set"))
from build_clean_matched import EDGES, bin_of  # noqa: E402,F401  (the record's added-line bins)
from freeze import added  # noqa: E402,F401  (added lines of a stored input)

TYPES = ("source", "header", "test")


def ftype(path):
    """As ../jev-headroom/headroom.py's ftype: test if the path names a test, else header or source."""
    p = path.lower()
    if "test" in p:
        return "test"
    if p.endswith((".h", ".hpp", ".hh", ".hxx", ".inl")):
        return "header"
    return "source"


def cell(path, code):
    """The matching cell (file type, added-line bin) of a change; the bin is None outside the record's bins."""
    return ftype(path), bin_of(added(code))
