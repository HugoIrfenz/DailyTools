import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_required.py")


class RequiredTests(unittest.TestCase):
    def run_tool(self, data, args=("name",)):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_valid(self):
        r = self.run_tool(b'name,age\nAda,2\nBudi,3\n')
        self.assertEqual((r.returncode, json.loads(r.stdout)), (0, {"rows": 2, "missing": []}))

    def test_blank_and_whitespace(self):
        r = self.run_tool(b'name,age\n,2\n  ,3\n')
        self.assertEqual((r.returncode, json.loads(r.stdout)), (1, {"rows": 2, "missing": [{"row": 1, "column": "name"}, {"row": 2, "column": "name"}]}))

    def test_multiple_columns_and_quoted_csv(self):
        r = self.run_tool(b'name,age\n"A,B",\n', ("name", "age"))
        self.assertEqual((r.returncode, json.loads(r.stdout)["missing"]), (1, [{"row": 1, "column": "age"}]))

    def test_header_only(self):
        r = self.run_tool(b'name,age\n')
        self.assertEqual((r.returncode, json.loads(r.stdout)), (0, {"rows": 0, "missing": []}))

    def test_invalid_input_no_output(self):
        for data in (b'', b'name,name\n', b'name,age\nAda\n', b'\xff'):
            with self.subTest(data=data):
                r = self.run_tool(data)
                self.assertEqual((r.returncode, r.stdout), (2, b''))


if __name__ == "__main__":
    unittest.main()
