import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("base32_codec.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['encode']], input=b'foo', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'MZXW6===')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'MZXW6===', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'foo')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['encode']], input=b'\x00\xff', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'AD7Q====')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'mzxw6===', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'MZXW6', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'MZXW6===\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_7(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['decode']], input=b'MZ======', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
