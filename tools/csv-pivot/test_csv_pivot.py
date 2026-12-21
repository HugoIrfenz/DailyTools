import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_pivot.py")
ARGS = ["id", "metric", "value"]


class PivotTests(unittest.TestCase):
    def run_tool(self, data, args=ARGS):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_pivot_and_missing_cells(self):
        data = b'id,metric,value\na,height,10\nb,width,20\na,width,30\n'
        r = self.run_tool(data)
        self.assertEqual((r.returncode, r.stdout), (0, b'id,height,width\na,10,30\nb,,20\n'))

    def test_quoted_fields(self):
        r = self.run_tool(b'id,metric,value\n"a,b","x,y","he said ""hi"""\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'id,"x,y"\n"a,b","he said ""hi"""\n'))

    def test_header_only(self):
        r = self.run_tool(b'id,metric,value\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'id\n'))

    def test_late_duplicate_has_no_partial_output(self):
        r = self.run_tool(b'id,metric,value\na,x,1\na,x,2\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_invalid_headers_and_rows(self):
        for data in (b'', b'id,id,value\n', b'id,metric,value\na,x\n', b'id,metric,value\na,,1\n', b'id,metric,value\na,id,1\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
