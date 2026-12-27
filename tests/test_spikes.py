from dataclasses import replace

from helpers import make_bars
from ohlc_validator import validate


def test_huge_candle_is_flagged():
    bars = make_bars(30)
    bars[12] = replace(bars[12], high=bars[12].high + 50)
    issues = validate(bars)
    assert [(i.code, i.index) for i in issues] == [("range_spike", 12)]
    assert "median range" in issues[0].message


def test_normal_series_is_clean():
    assert validate(make_bars(30)) == []


def test_short_series_is_not_judged():
    bars = make_bars(10)
    bars[5] = replace(bars[5], high=bars[5].high + 50)
    assert validate(bars) == []
