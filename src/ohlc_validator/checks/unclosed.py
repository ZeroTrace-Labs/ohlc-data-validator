from datetime import datetime, timedelta, timezone

from ..models import Issue
from ..registry import register

# Allowance for small clock differences between a data source and this machine.
CLOCK_SKEW = timedelta(seconds=5)


@register("unclosed")
def check_unclosed(bars, context):
    """A candle whose close_time is still in the future has not finished forming."""
    now = context.now or datetime.now(timezone.utc)
    for index, bar in enumerate(bars):
        if bar.close_time.tzinfo is None:
            continue  # the ordering check reports naive timestamps
        if bar.close_time > now + CLOCK_SKEW:
            yield Issue("unclosed_candle", "candle has not closed yet; its prices are not final", index)
