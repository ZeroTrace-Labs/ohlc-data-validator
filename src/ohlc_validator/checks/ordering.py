from ..models import Issue
from ..registry import register


def _aware(value) -> bool:
    return value.tzinfo is not None and value.utcoffset() is not None


@register("ordering")
def check_ordering(bars, context):
    """Timestamps must be timezone-aware, forward in time and unique."""
    previous = None
    for index, bar in enumerate(bars):
        if not (_aware(bar.open_time) and _aware(bar.close_time)):
            yield Issue("naive_timestamp", "open_time and close_time must include a timezone", index)
            continue
        if bar.close_time <= bar.open_time:
            yield Issue("invalid_time_range", "close_time must be later than open_time", index)
        if previous is not None:
            if bar.open_time == previous.open_time:
                yield Issue("duplicate_open_time", f"open_time {bar.open_time.isoformat()} appears more than once", index)
            elif bar.open_time < previous.open_time:
                yield Issue("out_of_order", "bar starts before the previous bar", index)
        previous = bar
