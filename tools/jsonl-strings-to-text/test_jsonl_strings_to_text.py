import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'"a"\n"b"\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a\nb\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'""\n"a\\nb"\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'\na\nb\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'"ok"\n12\n', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'\n', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("jsonl_strings_to_text.py")), *[]], input=b'"\\ud800"', capture_output=True)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(r.stdout, b'')
