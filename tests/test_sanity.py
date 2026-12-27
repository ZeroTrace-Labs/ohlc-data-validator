from dataclasses import replace

import pytest

from helpers import make_bars
from ohlc_validator import validate


def only_code(bar):
    return [issue.code for issue in validate([bar])]


def test_valid_candle_is_clean():
    assert only_code(make_bars(1)[0]) == []


@pytest.mark.parametrize("field", ["open", "high", "low", "close"])
@pytest.mark.parametrize("value", [0.0, -1.0, float("nan"), float("inf")])
def test_non_positive_or_non_finite_prices_are_invalid(field, value):
    bar = replace(make_bars(1)[0], **{field: value})
    assert "invalid_price" in only_code(bar)


def test_high_below_body_is_reported():
    bar = replace(make_bars(1)[0], high=99.0)  # close is 100.5
    assert only_code(bar) == ["high_below_body"]


def test_low_above_body_is_reported():
    bar = replace(make_bars(1)[0], low=101.0)  # open is 100
    assert only_code(bar) == ["low_above_body"]


def test_negative_volume_is_reported():
    assert only_code(replace(make_bars(1)[0], volume=-5.0)) == ["invalid_volume"]


def test_zero_volume_is_allowed():
    assert only_code(replace(make_bars(1)[0], volume=0.0)) == []
