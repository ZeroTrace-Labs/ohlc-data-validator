from dataclasses import replace
from datetime import datetime

from helpers import make_bars
from ohlc_validator import validate


def codes(issues):
    return [issue.code for issue in issues]


def test_duplicate_open_time_is_reported_on_the_second_bar():
    bars = make_bars(3)
    bars.insert(2, bars[1])
    issues = validate(bars)
    assert [(i.code, i.index) for i in issues] == [("duplicate_open_time", 2)]


def test_out_of_order_bar_is_reported():
    bars = make_bars(4)
    bars[2], bars[3] = bars[3], bars[2]
    assert "out_of_order" in codes(validate(bars))


def test_close_before_open_is_reported():
    bars = make_bars(2)
    bars[1] = replace(bars[1], close_time=bars[1].open_time)
    assert codes(validate(bars)) == ["invalid_time_range"]


def test_naive_timestamps_are_reported_without_crashing():
    bars = make_bars(2)
    naive = replace(bars[1], open_time=datetime(2026, 1, 5, 0, 1), close_time=datetime(2026, 1, 5, 0, 2))
    issues = validate([bars[0], naive])
    assert codes(issues) == ["naive_timestamp"] and issues[0].index == 1


def test_ordered_unique_bars_are_clean():
    assert validate(make_bars(20)) == []
