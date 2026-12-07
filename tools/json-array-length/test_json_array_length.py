import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'[1,{"a":[2,3]},null]', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'3\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'[]', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'0\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'{}', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'[NaN]', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'[1,]', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("json_array_length.py"))], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
