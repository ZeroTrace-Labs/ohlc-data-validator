from dataclasses import replace

from helpers import make_bars
from ohlc_validator import Severity, validate


def frozen(count):
    base = make_bars(count)
    first = base[0]
    return [replace(b, open=first.open, high=first.high, low=first.low, close=first.close) for b in base]


def test_ten_identical_bars_are_flagged_once():
    issues = validate(frozen(15))
    assert [(i.code, i.index, i.severity) for i in issues] == [("frozen_prices", 9, Severity.WARNING)]


def test_nine_identical_bars_are_fine():
    assert validate(frozen(9)) == []


def test_a_change_resets_the_run():
    bars = frozen(8) + make_bars(1, price=250.0) + frozen(8)
    assert [i.code for i in validate(bars)] == []


def test_varied_series_is_clean():
    assert validate(make_bars(40)) == []
