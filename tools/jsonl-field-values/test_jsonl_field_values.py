import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_field_values.py")


class FieldValuesTests(unittest.TestCase):
    def run_tool(self, data):
        return subprocess.run([sys.executable, str(SCRIPT), "value"], input=data, capture_output=True)

    def test_scalar_and_nested_values(self):
        r = self.run_tool(b'{"value":"a","id":1}\n{"value":{"n":[1,2]}}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'"a"\n{"n":[1,2]}\n'))

    def test_unicode_and_null(self):
        r = self.run_tool('{"value":"é"}\n{"value":null}\n'.encode())
        self.assertEqual((r.returncode, r.stdout), (0, '"é"\nnull\n'.encode()))

    def test_empty(self):
        r = self.run_tool(b'')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_later_missing_field_no_partial_output(self):
        r = self.run_tool(b'{"value":1}\n{}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_bad_records(self):
        for data in (b'\n', b'[]\n', b'{"value":NaN}\n', b'{"value":1,"value":2}\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
