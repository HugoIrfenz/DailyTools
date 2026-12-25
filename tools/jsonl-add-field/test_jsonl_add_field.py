import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_add_field.py")


class AddFieldTests(unittest.TestCase):
    def run_tool(self, data, args=("source", '"local"')):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_add_to_multiple_records(self):
        r = self.run_tool(b'{"id":1}\n{"id":2}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"id":1,"source":"local"}\n{"id":2,"source":"local"}\n'))

    def test_nested_value_and_unicode(self):
        r = self.run_tool(b'{}\n', ("extra", '{"label":"é"}'))
        self.assertEqual((r.returncode, r.stdout), (0, '{"extra":{"label":"é"}}\n'.encode()))

    def test_empty_input(self):
        r = self.run_tool(b'')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_late_collision_no_partial_output(self):
        r = self.run_tool(b'{}\n{"source":1}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_invalid_records(self):
        for data in (b'\n', b'[]\n', b'{"x":NaN}\n', b'{"x":1,"x":2}\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)

    def test_invalid_argument_value(self):
        self.assertNotEqual(self.run_tool(b'{}\n', ("x", "NaN")).returncode, 0)


if __name__ == "__main__":
    unittest.main()
