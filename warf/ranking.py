"""
The order in which to read reviewed changes, riskiest first (docs/spec/risk-list.md).

A change's risk comes from the probabilities its seats stated, not from Λ: Λ counts votes or caps their evidence
until there are labels, so many changes share one value.
"""
import math
import re

from .calibration import approve_logodds, p_reject_from_text
from .engine import logodds_tau

DEFECT_RATE = 0.02   # the share of defective changes risk_per_line assumes; 0.2% to 10% order nearly alike
_HUNK = re.compile(r"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")


def _stated(session: dict) -> list[tuple[dict, float]]:
    """The votes that state a probability, each with its p(REJECT). After a debate its votes count, the ones behind the
    verdict."""
    votes = (session.get("debate") or session)["votes"]
    return [(v, p) for v in votes if (p := p_reject_from_text(v["reasoning"])) is not None]


def risk(session: dict) -> float | None:
    """
    τ of the domain minus the mean log-odds for APPROVE of the seats that stated a probability; higher is riskier.

    None when no seat did (text agents state none).
    """
    stated = [approve_logodds(p) for _, p in _stated(session)]
    return logodds_tau(session["domain"]) - sum(stated) / len(stated) if stated else None


def mixed_seats(sessions: list[dict]) -> list[str]:
    """The seats whose probabilities come from more than one model or persona: such risks are not on one scale."""
    versions: dict[str, set] = {}
    for vote, _ in (x for session in sessions for x in _stated(session)):
        versions.setdefault(vote["agent"], set()).add((vote.get("model"), vote.get("persona")))
    return sorted(seat for seat, found in versions.items() if len(found) > 1)


def risk_per_line(risk: float, lines: int) -> float:
    """The chance of a defect at DEFECT_RATE over the lines to read, plus one; 0 when there is no line to read."""
    if lines == 0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-risk) * (1.0 - DEFECT_RATE) / DEFECT_RATE) / (lines + 1)


def changed_lines(patch: str) -> int:
    """Added plus removed lines of a unified diff, within the line counts of its hunk headers."""
    n = old_left = new_left = 0
    for line in patch.split("\n"):
        if old_left <= 0 and new_left <= 0:
            header = _HUNK.match(line)
            if header:
                old_left, new_left = int(header.group(1) or 1), int(header.group(2) or 1)
        elif line.startswith("+"):
            new_left -= 1
            n += 1
        elif line.startswith("-"):
            old_left -= 1
            n += 1
        elif not line.startswith("\\"):              # "\ No newline at end of file" is a line of neither side
            old_left -= 1
            new_left -= 1
    return n


def reading_order(changes: list, per_line: bool = False) -> list[tuple[float | None, object]]:
    """
    (risk, change) for every change, riskiest first, or by risk per line. A change has `record`, its session, and
    `lines`. Equal ones keep their order; those without a risk come last, the rejected ones first.
    """
    scored = [(risk(c.record), c) for c in changes]
    ranked = [x for x in scored if x[0] is not None]
    ranked.sort(key=lambda x: risk_per_line(x[0], x[1].lines) if per_line else x[0], reverse=True)
    return ranked + sorted((x for x in scored if x[0] is None), key=lambda x: x[1].record["decision"] != "REJECT")
