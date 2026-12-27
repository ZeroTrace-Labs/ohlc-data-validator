# Contributing

Thanks for helping. The project is small on purpose: standard library only, one check per module.

## Setup

```bash
git clone https://github.com/ZeroTrace-Labs/ohlc-data-validator
cd ohlc-data-validator
pip install -e ".[dev]"
pytest -q
```

## Adding a check

1. Create `src/ohlc_validator/checks/<name>.py`.
2. Decorate a function with `@register("<name>")`. It receives the bars and a `Context` and yields `Issue` objects. Importing happens automatically.
3. Use `Severity.ERROR` when the data is wrong and `Severity.WARNING` when it is only suspicious.
4. Never raise on bad data; report it as an issue. A check must cope with naive datetimes and non-finite numbers.
5. Add `tests/test_<name>.py` covering a clean case and each issue code.
6. Document the issue codes in `docs/checks.md`.

## Pull requests

Keep each pull request to one change. Describe what it checks and why, and make sure `pytest -q` passes.
