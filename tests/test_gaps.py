from datetime import datetime, timedelta, timezone

from helpers import make_bars
from ohlc_validator import Severity, validate


def test_missing_bar_is_reported_as_warning():
    bars = make_bars(6)
    del bars[3]
    issues = validate(bars, timeframe="M1")
    assert [(i.code, i.index, i.severity) for i in issues] == [("gap", 3, Severity.WARNING)]
    assert "1 bar" in issues[0].message


def test_gap_size_is_counted():
    bars = make_bars(10)
    del bars[3:6]
    assert "3 bar(s)" in validate(bars, timeframe="M1")[0].message


def test_no_timeframe_means_no_gap_check():
    bars = make_bars(6)
    del bars[3]
    assert validate(bars) == []


def test_contiguous_bars_have_no_gap():
    assert validate(make_bars(30, minutes=5), timeframe="M5") == []


def test_weekend_closure_is_ignored_by_default():
    friday = datetime(2026, 1, 9, 21, 0, tzinfo=timezone.utc)
    monday = datetime(2026, 1, 12, 0, 0, tzinfo=timezone.utc)
    before = make_bars(2, minutes=60, start=friday - timedelta(hours=1))   # 20:00, 21:00
    after = make_bars(2, minutes=60, start=monday)
    assert validate(before + after, timeframe="H1") == []


def test_weekend_gap_is_reported_when_not_ignored():
    friday = datetime(2026, 1, 9, 21, 0, tzinfo=timezone.utc)
    monday = datetime(2026, 1, 12, 0, 0, tzinfo=timezone.utc)
    bars = make_bars(1, minutes=60, start=friday) + make_bars(1, minutes=60, start=monday)
    assert [i.code for i in validate(bars, timeframe="H1", ignore_weekends=False)] == ["gap"]


def test_midweek_gap_is_not_mistaken_for_a_weekend():
    tuesday = datetime(2026, 1, 6, 10, 0, tzinfo=timezone.utc)
    bars = make_bars(1, minutes=60, start=tuesday) + make_bars(1, minutes=60, start=tuesday + timedelta(hours=5))
    assert [i.code for i in validate(bars, timeframe="H1")] == ["gap"]
