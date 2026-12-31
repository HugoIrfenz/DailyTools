import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("csv_column_width.py")
def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_widths_and_unicode(self):
        r = run('name,note\né,"a,b"\nlong,\n')
        self.assertEqual((r.returncode, r.stdout), (0, 'column,max_length\nname,4\nnote,3\n'))
    def test_header_only(self):
        self.assertEqual(run('a,b\n').stdout, 'column,max_length\na,0\nb,0\n')
    def test_invalid(self):
        for data in ('', 'a,a\n1,2\n', 'a,b\n1\n', 'a\n"bad\n'):
            with self.subTest(data=data):
                self.assertEqual(run(data).returncode, 2)
    def test_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / 'x.csv'
            path.write_text('a\nxy\n', encoding='utf-8')
            self.assertEqual(run('', str(path)).stdout, 'column,max_length\na,2\n')

if __name__ == '__main__':
    unittest.main()
