import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_frequency.py"))], input=b'b\na\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'{"line": "b", "count": 2}\n{"line": "a", "count": 1}\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_frequency.py"))], input=b'\r\n\r\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'{"line": "", "count": 2}\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_frequency.py"))], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_frequency.py"))], input=b'\xc3\xa9\n\xc3\xa9', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'{"line": "\xc3\xa9", "count": 2}\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("line_frequency.py"))], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
