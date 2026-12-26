import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("csv_to_markdown.py")


class ConvertTests(unittest.TestCase):
    def run_tool(self, data):
        return subprocess.run([sys.executable, str(SCRIPT)], input=data, capture_output=True)

    def test_basic_table(self):
        r = self.run_tool(b'name,age\nAda,2\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'| name | age |\n| --- | --- |\n| Ada | 2 |\n'))

    def test_pipe_and_backslash_escape(self):
        r = self.run_tool(b'name\n"A|B\\C"\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'| name |\n| --- |\n| A\\|B\\\\C |\n'))

    def test_header_only_and_bom(self):
        r = self.run_tool(b'\xef\xbb\xbfname,age\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'| name | age |\n| --- | --- |\n'))

    def test_invalid_later_row_no_partial_output(self):
        r = self.run_tool(b'name,age\nAda,2\nBudi\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_rejected_input(self):
        for data in (b'', b',age\n', b'name\n"a\nb"\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
