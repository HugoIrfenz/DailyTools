import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'a,b\n1,2\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"a"\n"b"\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'a,a,\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"a"\n"a"\n""\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'"a\nb",c\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"a\\nb"\n"c"\n')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'"bad', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("csv_header.py"))], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
