import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name('jsonl_key_frequency.py')
def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)

class Tests(unittest.TestCase):
    def test_counts_and_order(self):
        r = run('{"b":1,"a":null}\n{"b":2}\n')
        self.assertEqual((r.returncode, r.stdout), (0, '{"key": "a", "count": 1}\n{"key": "b", "count": 2}\n'))
    def test_empty_and_empty_object(self):
        self.assertEqual(run('').stdout, '')
        self.assertEqual(run('{}\n').stdout, '')
    def test_invalid(self):
        for data in ('\n', '[]\n', '{bad}\n'):
            with self.subTest(data=data):
                r = run(data)
                self.assertEqual(r.returncode, 2)
                self.assertEqual(r.stdout, '')
    def test_file_and_unicode(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / 'x.jsonl'
            path.write_text('{"café":1}\n', encoding='utf-8')
            self.assertIn('"café"', run('', str(path)).stdout)

if __name__ == '__main__':
    unittest.main()
