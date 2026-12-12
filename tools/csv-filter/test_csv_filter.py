import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("csv_filter.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['status', 'ready']], input=b'id,status\n1,ready\n2,not ready\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'id,status\n1,ready\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x', '--invert']], input=b'a\nx\ny\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\ny\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', '']], input=b'a,b\n,z\nx,y\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,b\n,z\n')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'a\ny\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'a,a\nx,x\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'a\nx,y\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'a\n"bad', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_7(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
