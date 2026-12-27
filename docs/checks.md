# Check reference

| Check | Issue code | Severity | Meaning |
|---|---|---|---|
| ordering | `naive_timestamp` | error | `open_time` or `close_time` has no timezone |
| ordering | `invalid_time_range` | error | `close_time` is not later than `open_time` |
| ordering | `duplicate_open_time` | error | Two bars start at the same time |
| ordering | `out_of_order` | error | A bar starts before the previous bar |
| sanity | `invalid_price` | error | A price is zero, negative, NaN or infinite |
| sanity | `high_below_body` | error | `high` is below open, close or low |
| sanity | `low_above_body` | error | `low` is above open, close or high |
| sanity | `invalid_volume` | error | Volume is negative or not finite |
| gaps | `gap` | warning | One or more bars are missing (needs `timeframe`) |
| unclosed | `unclosed_candle` | error | The candle's `close_time` is still in the future |

Gap detection ignores the weekly market closure (Friday 22:00 UTC to Sunday 24:00 UTC) unless `ignore_weekends=False`.

Which checks are available depends on which of them have been merged into your version of the library.
