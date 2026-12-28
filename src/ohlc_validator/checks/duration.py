from datetime import timedelta

from ..models import Issue, Severity
from ..registry import register
from ..validator_constants import TIMEFRAME_SECONDS


@register("duration")
def check_duration(bars, context):
    """With a timeframe, every candle must span exactly one period."""
    if context.timeframe is None:
        return
    period = timedelta(seconds=TIMEFRAME_SECONDS[context.timeframe])
    for index, bar in enumerate(bars):
        try:
            length = bar.close_time - bar.open_time
        except TypeError:  # naive vs aware: reported by the ordering check
            continue
        if length > timedelta(0) and length != period:
            yield Issue("unexpected_duration", f"candle spans {length} but {context.timeframe} should span {period}", index, Severity.WARNING)
