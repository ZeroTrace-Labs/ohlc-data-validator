"""Command-line interface: ohlc-validate prices.csv --timeframe M5"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone

from .models import Bar, Severity
from .validator import TIMEFRAME_SECONDS, validate

REQUIRED = ("open_time", "close_time", "open", "high", "low", "close")


def _time(value: str) -> datetime:
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    return datetime.fromisoformat(text)


def read_bars(path: str) -> list[Bar]:
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [name for name in REQUIRED if name not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"CSV is missing column(s): {', '.join(missing)}")
        bars = []
        for number, row in enumerate(reader, start=2):
            try:
                volume = row.get("volume")
                bars.append(Bar(
                    open_time=_time(row["open_time"]), close_time=_time(row["close_time"]),
                    open=float(row["open"]), high=float(row["high"]),
                    low=float(row["low"]), close=float(row["close"]),
                    volume=float(volume) if volume not in (None, "") else None,
                ))
            except (TypeError, ValueError) as error:
                raise ValueError(f"line {number}: {error}") from None
    return bars


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ohlc-validate", description="Validate a CSV of OHLC candles.")
    parser.add_argument("csv_file", help="columns: open_time, close_time, open, high, low, close[, volume]")
    parser.add_argument("--timeframe", choices=sorted(TIMEFRAME_SECONDS), help="enables gap detection")
    parser.add_argument("--now", help="ISO time to treat as 'now' (default: the real clock)")
    parser.add_argument("--include-weekends", action="store_true", help="report gaps that fall in the weekend closure")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="output format (default: text)")
    parser.add_argument("--fail-on-warning", action="store_true", help="exit with 1 on warnings too")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        bars = read_bars(args.csv_file)
        now = _time(args.now).astimezone(timezone.utc) if args.now else None
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    issues = validate(bars, timeframe=args.timeframe, now=now, ignore_weekends=not args.include_weekends)
    errors = sum(1 for i in issues if i.severity is Severity.ERROR)
    warnings = len(issues) - errors
    if args.format == "json":
        print(json.dumps({
            "bars": len(bars), "errors": errors, "warnings": warnings,
            "issues": [{"code": i.code, "severity": i.severity.value, "index": i.index, "message": i.message} for i in issues],
        }, indent=2))
    else:
        for issue in issues:
            print(f"{issue.severity.value:7} {issue.code:20} bar {issue.index}: {issue.message}")
        print(f"{len(bars)} bars checked: {errors} error(s), {warnings} warning(s)")
    return 1 if errors or (warnings and args.fail_on_warning) else 0


if __name__ == "__main__":
    raise SystemExit(main())
