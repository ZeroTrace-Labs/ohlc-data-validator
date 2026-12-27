from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Callable, Iterable, Sequence

from .models import Bar, Issue


@dataclass(frozen=True)
class Context:
    """Options shared by every check."""

    timeframe: str | None = None
    now: datetime | None = None
    ignore_weekends: bool = True


Check = Callable[[Sequence[Bar], Context], Iterable[Issue]]

_CHECKS: dict[str, Check] = {}


def register(name: str) -> Callable[[Check], Check]:
    """Register a check under a unique name. Checks run in name order."""

    def decorator(func: Check) -> Check:
        if name in _CHECKS:
            raise ValueError(f"check {name!r} is already registered")
        _CHECKS[name] = func
        return func

    return decorator


def registered_checks() -> list[tuple[str, Check]]:
    return sorted(_CHECKS.items())
