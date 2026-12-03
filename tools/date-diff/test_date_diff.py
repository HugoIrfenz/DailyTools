import subprocess
import sys
import unittest
from pathlib import Path
SCRIPT = Path(__file__).with_name("date_diff.py")
class DateTests(unittest.TestCase):
    def run_cli(self, start, end):
        return subprocess.run([sys.executable, SCRIPT, start, end], capture_output=True)
    def test_leap_day_reverse_and_same(self):
        for start,end,expected in (("2024-02-28","2024-03-01",b"2\n"),
                                   ("2024-03-01","2024-02-28",b"-2\n"),
                                   ("2024-02-29","2024-02-29",b"0\n")):
            result = self.run_cli(start,end)
            self.assertEqual((result.returncode,result.stdout),(0,expected))
    def test_year_boundary(self):
        result = self.run_cli("2026-12-31","2027-01-01")
        self.assertEqual((result.returncode,result.stdout),(0,b"1\n"))
    def test_invalid_formats_and_dates(self):
        for raw in ("20260228","2026-02-29","2026-W01-1"):
            result = self.run_cli(raw,"2026-12-01")
            self.assertEqual((result.returncode,result.stdout),(2,b""))
