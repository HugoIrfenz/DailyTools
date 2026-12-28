import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_drop_field.py")


class DropTests(unittest.TestCase):
    def run_tool(self, data):
        return subprocess.run([sys.executable, str(SCRIPT), "debug"], input=data, capture_output=True)

    def test_drop_preserves_other_fields(self):
        r = self.run_tool(b'{"id":1,"debug":true,"nested":{"x":2}}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"id":1,"nested":{"x":2}}\n'))

    def test_single_field_becomes_empty_object(self):
        r = self.run_tool(b'{"debug":null}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{}\n'))

    def test_multiple_records_and_empty_input(self):
        self.assertEqual(self.run_tool(b'{"debug":1}\n{"debug":2}\n').stdout, b'{}\n{}\n')
        self.assertEqual(self.run_tool(b'').stdout, b'')

    def test_late_missing_no_partial_output(self):
        r = self.run_tool(b'{"debug":1}\n{}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_bad_records(self):
        for data in (b'\n', b'[]\n', b'{"debug":NaN}\n', b'{"debug":1,"debug":2}\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
