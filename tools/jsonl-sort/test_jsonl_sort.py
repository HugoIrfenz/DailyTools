import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_sort.py")


class SortTests(unittest.TestCase):
    def run_tool(self, args, data):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_numeric_sort_stable(self):
        r = self.run_tool(["n"], b'{"n":2,"id":"a"}\n{"n":1}\n{"n":2,"id":"b"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"n":1}\n{"n":2,"id":"a"}\n{"n":2,"id":"b"}\n'))

    def test_reverse(self):
        r = self.run_tool(["--reverse", "x"], b'{"x":"a"}\n{"x":"z"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"x":"z"}\n{"x":"a"}\n'))

    def test_mixed_scalar_order(self):
        r = self.run_tool(["x"], b'{"x":"a"}\n{"x":2}\n{"x":false}\n{"x":null}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"x":null}\n{"x":false}\n{"x":2}\n{"x":"a"}\n'))

    def test_missing_field_no_partial_output(self):
        r = self.run_tool(["x"], b'{"x":1}\n{}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b"")

    def test_invalid_values(self):
        for data in (b'\n', b'[]\n', b'{"x":[]}\n', b'{"x":NaN}\n', b'\xff\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(["x"], data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
