import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("csv_number.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'a\nx\ny\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,row_number\nx,1\ny,2\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--name', 'id', '--start', '-2']], input=b'a\n"x\ny"\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,id\n"x\ny",-2\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'a\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,row_number\n')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'row_number\nx\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'a\nx,y\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
