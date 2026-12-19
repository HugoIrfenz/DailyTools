import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_filter.py")


class FilterTests(unittest.TestCase):
    def run_tool(self, args, data):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_match_and_preserve_record(self):
        r = self.run_tool(["kind", '"a"'], b'{"kind":"a", "n":1}\n{"kind":"b"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"kind":"a", "n":1}\n'))

    def test_invert_and_missing_field(self):
        r = self.run_tool(["--invert", "n", "1"], b'{"n":1}\n{"n":2}\n{}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"n":2}\n{}\n'))

    def test_bool_distinct_from_number(self):
        r = self.run_tool(["n", "1"], b'{"n":true}\n{"n":1}')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"n":1}\n'))

    def test_invalid_later_line_has_no_output(self):
        r = self.run_tool(["n", "1"], b'{"n":1}\nnot json\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b"")

    def test_blank_and_nonobject_rejected(self):
        for data in (b'\n', b'[]\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(["n", "1"], data).returncode, 0)

    def test_invalid_utf8_rejected(self):
        self.assertNotEqual(self.run_tool(["n", "1"], b'\xff\n').returncode, 0)

    def test_nonfinite_rejected(self):
        self.assertNotEqual(self.run_tool(["n", "1"], b'{"n":NaN}\n').returncode, 0)
        self.assertNotEqual(self.run_tool(["n", "NaN"], b'{"n":1}\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
