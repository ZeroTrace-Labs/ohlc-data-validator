import pytest

from ohlc_validator import registry
from ohlc_validator.cli import main
from ohlc_validator.models import Issue, Severity

HEADER = "open_time,close_time,open,high,low,close,volume\n"
ROWS = (
    "2026-01-05T00:00:00Z,2026-01-05T00:01:00Z,100,101,99,100.5,10\n"
    "2026-01-05T00:01:00Z,2026-01-05T00:02:00Z,100.5,102,100,101,12\n"
)


@pytest.fixture
def csv_file(tmp_path):
    path = tmp_path / "bars.csv"
    path.write_text(HEADER + ROWS)
    return str(path)


def add_check(monkeypatch, severity):
    monkeypatch.setitem(registry._CHECKS, "zz-test", lambda bars, ctx: [Issue("demo", "demo issue", 1, severity)])


def test_clean_file_exits_zero(csv_file, capsys):
    assert main([csv_file, "--timeframe", "M1", "--now", "2026-01-06T00:00:00Z"]) == 0
    assert "2 bars checked: 0 error(s), 0 warning(s)" in capsys.readouterr().out


def test_error_issue_exits_one(csv_file, monkeypatch, capsys):
    add_check(monkeypatch, Severity.ERROR)
    assert main([csv_file]) == 1
    assert "demo" in capsys.readouterr().out


def test_warning_only_fails_when_requested(csv_file, monkeypatch):
    add_check(monkeypatch, Severity.WARNING)
    assert main([csv_file]) == 0
    assert main([csv_file, "--fail-on-warning"]) == 1


def test_missing_column_exits_two(tmp_path, capsys):
    path = tmp_path / "bad.csv"
    path.write_text("open_time,close_time,open\n")
    assert main([str(path)]) == 2
    assert "missing column" in capsys.readouterr().err


def test_bad_number_reports_the_line(tmp_path, capsys):
    path = tmp_path / "bad.csv"
    path.write_text(HEADER + "2026-01-05T00:00:00Z,2026-01-05T00:01:00Z,abc,1,1,1,\n")
    assert main([str(path)]) == 2
    assert "line 2" in capsys.readouterr().err


def test_missing_file_exits_two(capsys):
    assert main(["does-not-exist.csv"]) == 2
