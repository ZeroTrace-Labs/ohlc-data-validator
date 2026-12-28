from dataclasses import replace

from helpers import make_bars
from ohlc_validator import validate


def with_volume(values):
    return [replace(bar, volume=v) for bar, v in zip(make_bars(len(values)), values)]


def test_five_zero_volume_bars_in_a_row_are_flagged():
    issues = validate(with_volume([5, 0, 0, 0, 0, 0, 0, 7]))
    assert [(i.code, i.index) for i in issues] == [("zero_volume_run", 5)]


def test_four_zero_volume_bars_are_fine():
    assert validate(with_volume([0, 0, 0, 0, 3])) == []


def test_missing_volume_is_not_treated_as_zero():
    assert validate(make_bars(10)) == []


def test_nonzero_volume_resets_the_run():
    assert validate(with_volume([0, 0, 0, 0, 1, 0, 0, 0, 0])) == []
