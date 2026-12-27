import pytest

from helpers import make_bars
from ohlc_validator import validate


def test_clean_data_has_no_issues():
    assert validate(make_bars(10), timeframe="M1") == []


def test_empty_input_is_fine():
    assert validate([]) == []


def test_unknown_timeframe_is_rejected():
    with pytest.raises(ValueError):
        validate(make_bars(2), timeframe="M7")
