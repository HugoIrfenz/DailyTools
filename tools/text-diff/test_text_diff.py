import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('text_diff.py')

class Tests(unittest.TestCase):
    def run_diff(self, left, right, *args):
        with tempfile.TemporaryDirectory() as temp:
            a, b = pathlib.Path(temp)/'a', pathlib.Path(temp)/'b'
            a.write_bytes(left)
            b.write_bytes(right)
            return subprocess.run([sys.executable, str(SCRIPT), str(a), str(b), *args], capture_output=True)

    def test_changed(self):
        r = self.run_diff(b'one\ntwo\n', b'one\nthree\n')
        self.assertEqual(r.returncode, 1)
        self.assertIn(b'@@ -1,2 +1,2 @@\n one\n-two\n+three\n', r.stdout)

    def test_equal_and_empty(self):
        for value in (b'', b'a\n'):
            r = self.run_diff(value, value)
            self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_final_newline(self):
        r = self.run_diff(b'a', b'a\n', '--context', '0')
        self.assertEqual(r.returncode, 1)
        self.assertIn(b'-a\n\\ No newline at end of file\n+a\n', r.stdout)

    def test_unicode_addition(self):
        r = self.run_diff(b'', 'café\n'.encode())
        self.assertEqual(r.returncode, 1)
        self.assertIn('+café\n'.encode(), r.stdout)

    def test_invalid_utf8(self):
        r = self.run_diff(b'\xff', b'a')
        self.assertEqual((r.returncode, r.stdout), (2, b''))

    def test_invalid_context(self):
        r = self.run_diff(b'a', b'b', '--context', '-1')
        self.assertEqual((r.returncode, r.stdout), (2, b''))

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as temp:
            r = subprocess.run([sys.executable, str(SCRIPT), temp+'/missing', temp+'/absent'], capture_output=True)
        self.assertEqual((r.returncode, r.stdout), (2, b''))
