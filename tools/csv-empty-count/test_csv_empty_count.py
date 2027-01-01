import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("csv_empty_count.py")
def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_counts_exact_empty_only(self):
        r = run('name,note\nAna,\n, \nBo,ok\n')
        self.assertEqual((r.returncode, r.stdout), (0, 'column,empty,rows\nname,1,3\nnote,1,3\n'))
    def test_header_only(self):
        self.assertEqual(run('a,b\n').stdout, 'column,empty,rows\na,0,0\nb,0,0\n')
    def test_quoted_newline(self):
        self.assertEqual(run('a,b\n"x\ny",\n').stdout, 'column,empty,rows\na,0,1\nb,1,1\n')
    def test_invalid(self):
        for data in ('', 'a,a\n1,2\n', 'a,b\n1\n', 'a\n"bad\n'):
            with self.subTest(data=data):
                r = run(data)
                self.assertEqual(r.returncode, 2)
                self.assertEqual(r.stdout, '')
    def test_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / 'input.csv'
            path.write_text('a\n""\n', encoding='utf-8')
            self.assertEqual(run('', str(path)).stdout, 'column,empty,rows\na,1,1\n')

if __name__ == '__main__':
    unittest.main()
