import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_to_csv.py")


class ConvertTests(unittest.TestCase):
    def run_tool(self, args, data):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_union_of_keys_and_csv_quoting(self):
        r = self.run_tool([], b'{"name":"A,B","n":2}\n{"n":3,"extra":"yes"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'name,n,extra\n"A,B",2,\n,3,yes\n'))

    def test_explicit_columns_and_empty_input(self):
        r = self.run_tool(["--columns", "n,name"], b'{"name":"a","n":1}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'n,name\n1,a\n'))
        r = self.run_tool(["--columns", "n"], b'')
        self.assertEqual((r.returncode, r.stdout), (0, b'n\n'))

    def test_scalar_rendering(self):
        r = self.run_tool([], b'{"a":null,"b":true,"c":false,"d":1.5}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'a,b,c,d\n,true,false,1.5\n'))

    def test_bad_later_row_has_no_output(self):
        r = self.run_tool([], b'{"a":1}\n{"a":[]}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b"")

    def test_invalid_records(self):
        for data in (b'\n', b'[]\n', b'{"x":1,"x":2}\n', b'{"x":NaN}\n', b'\xff\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool([], data).returncode, 0)

    def test_unlisted_column_rejected(self):
        self.assertNotEqual(self.run_tool(["--columns", "a"], b'{"b":2}\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
