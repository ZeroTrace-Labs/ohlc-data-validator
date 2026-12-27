from __future__ import annotations

from datetime import datetime
from typing import Sequence

from . import checks  # noqa: F401  (importing registers the checks)
from .models import Bar, Issue
from .registry import Context, registered_checks

TIMEFRAME_SECONDS = {
    "M1": 60, "M5": 300, "M15": 900, "M30": 1800,
    "H1": 3600, "H4": 14400, "D1": 86400, "W1": 604800,
}


def validate(
    bars: Sequence[Bar],
    *,
    timeframe: str | None = None,
    now: datetime | None = None,
    ignore_weekends: bool = True,
) -> list[Issue]:
    """Run every registered check and return the issues, ordered by bar index."""
    if timeframe is not None and timeframe not in TIMEFRAME_SECONDS:
        raise ValueError(f"unknown timeframe {timeframe!r}; use one of {sorted(TIMEFRAME_SECONDS)}")
    context = Context(timeframe=timeframe, now=now, ignore_weekends=ignore_weekends)
    issues: list[Issue] = []
    for _name, check in registered_checks():
        issues.extend(check(bars, context))
    return sorted(issues, key=lambda issue: (issue.index, issue.code))
