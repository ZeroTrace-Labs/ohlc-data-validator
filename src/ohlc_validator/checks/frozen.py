from ..models import Issue, Severity
from ..registry import register

FROZEN_RUN = 10  # consecutive identical candles that suggest a stuck data feed


@register("frozen")
def check_frozen_prices(bars, context):
    """Many identical candles in a row usually mean the feed stopped updating."""
    run, previous = 0, None
    for index, bar in enumerate(bars):
        key = (bar.open, bar.high, bar.low, bar.close)
        run = run + 1 if key == previous else 1
        previous = key
        if run == FROZEN_RUN:  # reported once per run
            yield Issue("frozen_prices", f"OHLC unchanged for {FROZEN_RUN} consecutive bars (possible stuck feed)", index, Severity.WARNING)
