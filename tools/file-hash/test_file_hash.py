import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('file_hash.py')

class Tests(unittest.TestCase):
    def run_hash(self, *args, data=b''):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_known_abc(self):
        r = self.run_hash(data=b'abc')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\n')

    def test_empty(self):
        r = self.run_hash('-')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n')

    def test_binary_file_and_multiple_chunks(self):
        data = bytes(range(256)) * 10000
        with tempfile.TemporaryDirectory() as temp:
            path = pathlib.Path(temp)/'file with spaces.bin'
            path.write_bytes(data)
            r = self.run_hash(str(path))
            self.assertEqual(path.read_bytes(), data)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.decode(), hashlib.sha256(data).hexdigest()+'\n')

    def test_missing_and_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            for path in (temp+'/missing', temp):
                r = self.run_hash(path)
                self.assertEqual((r.returncode, r.stdout), (2, b''))
                self.assertIn(b'error:', r.stderr)
