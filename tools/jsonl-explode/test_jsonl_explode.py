import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_explode.py")


class ExplodeTests(unittest.TestCase):
    def run_tool(self, data):
        return subprocess.run([sys.executable, str(SCRIPT), "items"], input=data, capture_output=True)

    def test_expand_array(self):
        r = self.run_tool(b'{"id":1,"items":["a","b"]}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"id":1,"items":"a"}\n{"id":1,"items":"b"}\n'))

    def test_empty_array_emits_no_record(self):
        r = self.run_tool(b'{"id":1,"items":[]}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_nested_values_and_multiple_records(self):
        r = self.run_tool(b'{"items":[{"x":1},null]}\n{"items":[2]}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"items":{"x":1}}\n{"items":null}\n{"items":2}\n'))

    def test_late_error_no_partial_output(self):
        r = self.run_tool(b'{"items":[1]}\n{"items":1}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_bad_records(self):
        for data in (b'\n', b'[]\n', b'{}\n', b'{"items":NaN}\n', b'{"items":[],"items":[]}\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
