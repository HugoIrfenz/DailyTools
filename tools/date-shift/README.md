# Date Shift

Shift an ISO calendar date by a signed number of days. Requires Python 3.9+ with no third-party packages.

```bash
python tools/date-shift/date_shift.py 2024-02-28 2
python tools/date-shift/date_shift.py 2026-12-01 -1
```

These print `2024-03-01` and `2026-11-30`. Input must use YYYY-MM-DD. Dates stay within years 1 through 9999. The tool does not use times, time zones, or holiday calendars.
