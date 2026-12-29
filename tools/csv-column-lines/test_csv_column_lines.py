import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_column_lines.py")


class ColumnLinesTests(unittest.TestCase):
    def run_tool(self, data, column="name"):
        return subprocess.run([sys.executable, str(SCRIPT), column], input=data, capture_output=True)

    def test_extract_and_unquote(self):
        r = self.run_tool(b'name,age\n"A,B",2\nC,3\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'A,B\nC\n'))

    def test_empty_cell_and_header_only(self):
        self.assertEqual(self.run_tool(b'name,age\n,2\n').stdout, b'\n')
        self.assertEqual(self.run_tool(b'name,age\n').stdout, b'')

    def test_bom_and_unicode(self):
        r = self.run_tool(b'\xef\xbb\xbfname\n' + 'Éva\n'.encode())
        self.assertEqual((r.returncode, r.stdout), (0, 'Éva\n'.encode()))

    def test_late_width_error_no_output(self):
        r = self.run_tool(b'name,age\nAda,2\nBudi\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_invalid_input(self):
        for data in (b'', b'name,name\n', b'age\n1\n', b'name\n"a\nb"\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
