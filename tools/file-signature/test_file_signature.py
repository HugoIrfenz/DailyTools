import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('file_signature.py')
def run(data):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / 'sample'
        p.write_bytes(data)
        return subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_known(self):
        for data, name in [(b'%PDF-1.7', 'PDF'), (b'\x89PNG\r\n\x1a\nmore', 'PNG'), (b'PK\x03\x04', 'ZIP'), (b'\x1f\x8b', 'GZIP'), (b'SQLite format 3\x00', 'SQLite')]:
            with self.subTest(name=name):
                self.assertEqual(run(data).stdout, '{"format": "' + name + '"}\n')
    def test_unknown_and_empty(self):
        for data in (b'', b'hello'):
            self.assertEqual(run(data).stdout, '{"format": "unknown"}\n')
    def test_missing(self):
        r = subprocess.run([sys.executable, str(SCRIPT), '/no-such-file-for-test'], text=True, capture_output=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn('file-signature:', r.stderr)

if __name__ == '__main__':
    unittest.main()
