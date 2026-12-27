import math

from ..models import Issue
from ..registry import register


@register("sanity")
def check_price_sanity(bars, context):
    """Prices must be finite and positive and the candle shape must be possible."""
    for index, bar in enumerate(bars):
        prices = (bar.open, bar.high, bar.low, bar.close)
        if any(not math.isfinite(p) or p <= 0 for p in prices):
            yield Issue("invalid_price", "prices must be finite numbers greater than zero", index)
        else:
            if bar.high < max(bar.open, bar.close, bar.low):
                yield Issue("high_below_body", "high is lower than open, close or low", index)
            if bar.low > min(bar.open, bar.close, bar.high):
                yield Issue("low_above_body", "low is higher than open, close or high", index)
        if bar.volume is not None and (not math.isfinite(bar.volume) or bar.volume < 0):
            yield Issue("invalid_volume", "volume must be a finite number, zero or more", index)
