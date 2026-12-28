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
    bars = frozen(17)
    bars[8] = replace(bars[8], open=250.0, high=251.0, low=249.0, close=250.5)  # breaks the run
    assert validate(bars) == []


def test_varied_series_is_clean():
    assert validate(make_bars(40)) == []
