import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('extension_count.py')
def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_nested_case_and_extensionless(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / 'nested').mkdir()
            for name in ('a.TXT', 'nested/b.txt', 'README', '.env'):
                (root / name).write_text('x')
            r = run(root)
            self.assertEqual((r.returncode, r.stdout), (0, '{"extension": ".txt", "files": 2}\n{"extension": "[none]", "files": 2}\n'))
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(d).stdout, '')
    def test_missing_directory(self):
        self.assertNotEqual(run('/no-such-extension-count-directory').returncode, 0)
    def test_ignores_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / 'a.txt').write_text('x')
            (root / 'b.txt').symlink_to(root / 'a.txt')
            self.assertEqual(run(root).stdout, '{"extension": ".txt", "files": 1}\n')

if __name__ == '__main__':
    unittest.main()
