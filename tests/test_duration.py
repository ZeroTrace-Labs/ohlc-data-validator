from dataclasses import replace
from datetime import timedelta

from helpers import make_bars
from ohlc_validator import validate


def test_matching_duration_is_clean():
    assert validate(make_bars(10, minutes=5), timeframe="M5") == []


def test_wrong_duration_is_flagged():
    bars = make_bars(5, minutes=5)
    bars[2] = replace(bars[2], close_time=bars[2].open_time + timedelta(minutes=3))
    issues = validate(bars, timeframe="M5")
    assert [(i.code, i.index) for i in issues] == [("unexpected_duration", 2)]


def test_no_timeframe_skips_the_check():
    bars = make_bars(3, minutes=5)
    assert validate(bars) == []


def test_non_positive_duration_is_left_to_the_ordering_check():
    bars = make_bars(2)
    bars[1] = replace(bars[1], close_time=bars[1].open_time)
    assert [i.code for i in validate(bars, timeframe="M1")] == ["invalid_time_range"]
