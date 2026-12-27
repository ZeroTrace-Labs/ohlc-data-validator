from datetime import timedelta

from ..models import Issue, Severity
from ..registry import register
from ..validator_constants import TIMEFRAME_SECONDS

# More missing bars than this cannot be a normal weekend closure.
_MAX_WEEKEND_BARS = 4000


def _is_weekend(moment) -> bool:
    """Saturday, Sunday, or Friday from 22:00 UTC (typical FX weekly close)."""
    day = moment.weekday()
    return day in (5, 6) or (day == 4 and moment.hour >= 22)


def _all_missing_in_weekend(start, missing, period) -> bool:
    if missing > _MAX_WEEKEND_BARS:
        return False
    return all(_is_weekend(start + period * n) for n in range(missing))


@register("gaps")
def check_gaps(bars, context):
    """Report missing bars between consecutive candles (needs a timeframe)."""
    if context.timeframe is None:
        return
    period = timedelta(seconds=TIMEFRAME_SECONDS[context.timeframe])
    for index in range(1, len(bars)):
        previous, bar = bars[index - 1], bars[index]
        try:
            expected = previous.open_time + period
            if bar.open_time <= expected:
                continue
            missing = int((bar.open_time - expected) / period)
        except TypeError:  # naive vs aware datetimes: the ordering check reports these
            continue
        if missing < 1:
            continue
        if context.ignore_weekends and _all_missing_in_weekend(expected, missing, period):
            continue
        yield Issue("gap", f"{missing} bar(s) missing before this bar", index, Severity.WARNING)
