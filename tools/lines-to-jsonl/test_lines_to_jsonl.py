import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'a\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"a"\n"b"\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'\r\nx\r\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'""\n"x"\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'"a"\tb\\c', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"\\"a\\"\\tb\\\\c"\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'\xc3\xa9\nx', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'"\xc3\xa9"\n"x"\n')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("lines_to_jsonl.py"))], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
