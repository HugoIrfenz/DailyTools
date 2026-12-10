import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("json_type.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'{}', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'object\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'[]', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'array\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'"hi"', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'string\n')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'12.5', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'number\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'true', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'boolean\n')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'null', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'null\n')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'NaN', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_7(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'{} {}', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_8(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
