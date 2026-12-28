import math
from statistics import median

from ..models import Issue, Severity
from ..registry import register

MIN_BARS = 20
SPIKE_FACTOR = 10.0


@register("spikes")
def check_range_spikes(bars, context):
    """A candle many times wider than typical is often a bad tick, not real movement."""
    ranges = {}
    for index, bar in enumerate(bars):
        if all(math.isfinite(p) for p in (bar.high, bar.low)) and bar.high >= bar.low:
            ranges[index] = bar.high - bar.low
    if len(ranges) < MIN_BARS:
        return
    typical = median(ranges.values())
    if typical <= 0:
        return
    for index, size in ranges.items():
        if size > SPIKE_FACTOR * typical:
            yield Issue("range_spike", f"range is {size / typical:.1f}x the median range; check for a bad tick", index, Severity.WARNING)
