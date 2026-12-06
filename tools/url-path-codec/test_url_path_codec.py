import pathlib
import subprocess
import sys
import unittest

class Tests(unittest.TestCase):
    def test_encode(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['encode']], input=b'a/b +', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a%2Fb%20%2B')
    def test_decode(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['decode']], input=b'a%2Fb%20+', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'a/b +')
    def test_unicode(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['decode']], input=b'caf%C3%A9', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'caf\xc3\xa9')
    def test_empty(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['encode']], input=b'', capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_bad_escape(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['decode']], input=b'%2G', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_bad_utf8(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['decode']], input=b'%FF', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
    def test_raw_invalid(self):
        r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("url_path_codec.py")), *['encode']], input=b'\xff', capture_output=True)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertEqual(r.stdout, b'')
