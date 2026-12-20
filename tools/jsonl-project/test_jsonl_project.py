import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_project.py")


class ProjectTests(unittest.TestCase):
    def run_tool(self, args, data):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_select_and_reorder(self):
        r = self.run_tool(["name", "id"], b'{"id":1,"extra":9,"name":"Ada"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"name":"Ada","id":1}\n'))

    def test_nested_and_unicode_values_retained(self):
        r = self.run_tool(["value"], '{"value":{"label":"é","list":[1,null]}}\n'.encode())
        self.assertEqual((r.returncode, r.stdout), (0, '{"value":{"label":"é","list":[1,null]}}\n'.encode()))

    def test_empty_input(self):
        r = self.run_tool(["id"], b"")
        self.assertEqual((r.returncode, r.stdout), (0, b""))

    def test_late_missing_field_no_partial_output(self):
        r = self.run_tool(["id"], b'{"id":1}\n{}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b"")

    def test_invalid_records(self):
        for data in (b'\n', b'[]\n', b'{"id":1,"id":2}\n', b'{"id":NaN}\n', b'\xff\n'):
            with self.subTest(data=data):
                r = self.run_tool(["id"], data)
                self.assertNotEqual(r.returncode, 0)
                self.assertEqual(r.stdout, b"")

    def test_duplicate_requested_fields(self):
        self.assertNotEqual(self.run_tool(["id", "id"], b'{"id":1}\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
