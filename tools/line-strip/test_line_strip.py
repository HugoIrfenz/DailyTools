import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("line_strip.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b' a \n\tb\t\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\nb\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b' a  b \r\n \r\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a  b\n\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'last ', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'last\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xe2\x80\x83caf\xc3\xa9\xc2\xa0\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'caf\xc3\xa9\n')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
