# ohlc-data-validator

Small, dependency-free Python library that checks OHLC (candlestick) market data before it is used for analysis or backtesting.

Bad candles quietly corrupt indicators: duplicated bars, bars out of order, impossible prices, gaps, and candles that are still forming. This library reports them as structured issues instead of letting them pass.

```python
from ohlc_validator import Bar, validate

issues = validate(bars, timeframe="M5")
for issue in issues:
    print(issue.severity.value, issue.code, issue.index, issue.message)
```

## Status

Early development. Checks are added one at a time, each as its own module under `src/ohlc_validator/checks/` and registered with `@register("name")`.

## Development

```bash
pip install -e ".[dev]"
pytest -q
```

## License

MIT
