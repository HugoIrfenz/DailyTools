import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('jsonl_null_count.py')
def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_counts_null_separately_from_missing(self):
        r = run('{"a":null,"b":false}\n{"a":0}\n{"b":null}\n')
        self.assertEqual((r.returncode, r.stdout), (0, '{"key": "a", "present": 2, "null": 1}\n{"key": "b", "present": 2, "null": 1}\n'))
    def test_empty(self):
        self.assertEqual(run('').stdout, '')
        self.assertEqual(run('{}\n').stdout, '')
    def test_invalid(self):
        for data in ('\n', '[]\n', '{bad}\n'):
            with self.subTest(data=data):
                r = run(data)
                self.assertEqual((r.returncode, r.stdout), (2, ''))
    def test_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / 'input.jsonl'
            path.write_text('{"x":null}\n', encoding='utf-8')
            self.assertIn('"null": 1', run('', str(path)).stdout)

if __name__ == '__main__':
    unittest.main()
