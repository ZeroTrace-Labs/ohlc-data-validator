from datetime import timedelta

from helpers import START, make_bars
from ohlc_validator import validate


def test_candle_closing_in_the_future_is_flagged():
    bars = make_bars(5)
    now = bars[-1].open_time + timedelta(seconds=30)  # last candle still forming
    assert [(i.code, i.index) for i in validate(bars, now=now)] == [("unclosed_candle", 4)]


def test_closed_candles_are_clean():
    bars = make_bars(5)
    assert validate(bars, now=bars[-1].close_time) == []


def test_small_clock_skew_is_tolerated():
    bars = make_bars(1)
    assert validate(bars, now=bars[0].close_time - timedelta(seconds=3)) == []


def test_default_now_is_the_real_clock():
    assert validate(make_bars(3, start=START)) == []  # 2026-01-05 is in the past
