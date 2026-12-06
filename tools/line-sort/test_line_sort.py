import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_normal(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *[]], input=b'b\na\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\nb\nb\n')
    def test_options(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *['--reverse', '--unique']], input=b'b\na\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'b\na\n')
    def test_empty(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_blank_crlf(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *[]], input=b'z\r\n\r\na', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'\na\nz\n')
    def test_unicode(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *[]], input=b'\xc3\xa9\na\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\n\xc3\xa9\n')
    def test_invalid(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_sort.py")), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
