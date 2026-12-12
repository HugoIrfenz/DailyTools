import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("line_affix.py")

class Tests(unittest.TestCase):
    def test_case_0(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--prefix', '[', '--suffix', ']']], input=b'a\nb\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'[a]\n[b]\n')
    def test_case_1(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--suffix', ',']], input=b'a\r\n\r\nb', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a,\n,\nb,\n')
    def test_case_2(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_3(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--prefix', 'é']], input=b'x\n', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'\xc3\xa9x\n')
    def test_case_4(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *['--suffix', '\n']], input=b'a', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_case_5(self):
        r = subprocess.run([sys.executable, str(SCRIPT), *[]], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
