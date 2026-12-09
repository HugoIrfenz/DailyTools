import pathlib
import subprocess
import sys
import unittest
import uuid

SCRIPT = pathlib.Path(__file__).with_name("csv_add_column.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['source', 'local']], input=b'id\n1\n2\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'id,source\n1,local\n2,local\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['tag', 'x,y']], input=b'a\n"one\ntwo"\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,tag\n"one\ntwo","x,y"\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['tag', '']], input=b'a\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,tag\n')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['a', 'x']], input=b'a\n1\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['b', 'x']], input=b'a\n1,2\n', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['b', 'x']], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_6(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['b', 'x']], input=b'a\n"bad', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_7(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['b', 'x']], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
