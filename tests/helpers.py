from datetime import datetime, timedelta, timezone

from ohlc_validator import Bar

START = datetime(2026, 1, 5, tzinfo=timezone.utc)  # a Monday


def make_bars(count, minutes=1, start=START, price=100.0):
    return [
        Bar(
            open_time=start + timedelta(minutes=i * minutes),
            close_time=start + timedelta(minutes=(i + 1) * minutes),
            open=price + (i % 7) * 0.1, high=price + 1 + (i % 7) * 0.1,
            low=price - 1 + (i % 7) * 0.1, close=price + 0.5 + (i % 7) * 0.1,
        )
        for i in range(count)
    ]
