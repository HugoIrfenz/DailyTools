import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("line_join.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'a\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,b')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--separator', ' | ']], input=b'a\r\n\r\nb', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a |  | b')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--separator', '']], input=b'a\nb', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'ab')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xc3\xa9\nx', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'\xc3\xa9,x')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
