from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Severity(str, Enum):
    ERROR = "error"      # the data is wrong and should not be used
    WARNING = "warning"  # the data is suspicious or incomplete


@dataclass(frozen=True)
class Bar:
    """One candle. Times must be timezone-aware."""

    open_time: datetime
    close_time: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float | None = None


@dataclass(frozen=True)
class Issue:
    """A problem found in a series of bars; `index` points into the input list."""

    code: str
    message: str
    index: int
    severity: Severity = Severity.ERROR
