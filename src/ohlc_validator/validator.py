from __future__ import annotations

from datetime import datetime
from typing import Sequence

from . import checks  # noqa: F401  (importing registers the checks)
from .models import Bar, Issue
from .registry import Context, registered_checks
from .validator_constants import TIMEFRAME_SECONDS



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
