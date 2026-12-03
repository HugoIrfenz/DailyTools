# Date Diff

Print the signed calendar-day difference between two ISO dates. Requires Python 3.9+ with no third-party packages.

```bash
python tools/date-diff/date_diff.py 2024-02-28 2024-03-01
```

This prints `2`. Reversing the dates produces `-2`. Inputs must use YYYY-MM-DD. The result excludes the start date and includes the end date for forward ranges. It does not use times, time zones, or holiday calendars.
