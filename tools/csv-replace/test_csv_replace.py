import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("csv_replace.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['status', 'pending', 'ready']], input=b'id,status\n1,pending\n2,not pending\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'id,status\n1,ready\n2,not pending\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', '', 'x,y']], input=b'a,b\n,z\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,b\n"x,y",z\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x', 'y']], input=b'a,a\nx,x\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['z', 'x', 'y']], input=b'a\nx\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x', 'y']], input=b'a\nx,z\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x', 'y']], input=b'a\n"bad', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x', 'y']], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
