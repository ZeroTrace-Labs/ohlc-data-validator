import json

from ohlc_validator import registry
from ohlc_validator.cli import main
from ohlc_validator.models import Issue, Severity

CSV = (
    "open_time,close_time,open,high,low,close\n"
    "2026-01-05T00:00:00Z,2026-01-05T00:01:00Z,100,101,99,100.5\n"
)


def test_json_output_is_valid_and_complete(tmp_path, monkeypatch, capsys):
    path = tmp_path / "b.csv"
    path.write_text(CSV)
    monkeypatch.setitem(registry._CHECKS, "zz-test", lambda bars, ctx: [Issue("demo", "demo issue", 0, Severity.WARNING)])
    assert main([str(path), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["bars"] == 1 and data["errors"] == 0 and data["warnings"] == 1
    assert data["issues"] == [{"code": "demo", "severity": "warning", "index": 0, "message": "demo issue"}]


def test_json_output_for_clean_file(tmp_path, capsys):
    path = tmp_path / "b.csv"
    path.write_text(CSV)
    assert main([str(path), "--format", "json", "--now", "2026-02-01T00:00:00Z"]) == 0
    assert json.loads(capsys.readouterr().out)["issues"] == []
