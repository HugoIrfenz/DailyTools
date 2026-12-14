import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('text_split.py')

class Tests(unittest.TestCase):
    def run_split(self, *args, data=b''):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_literal_and_empty_parts(self):
        r = self.run_split('::', data=b'::a::::b::')
        self.assertEqual((r.returncode, r.stdout), (0, b'""\n"a"\n""\n"b"\n""\n'))

    def test_maxsplit(self):
        r = self.run_split(',', '--maxsplit', '1', data=b'a,b,c')
        self.assertEqual((r.returncode, r.stdout), (0, b'"a"\n"b,c"\n'))
        r = self.run_split(',', '--maxsplit', '0', data=b'a,b')
        self.assertEqual(r.stdout, b'"a,b"\n')
        self.assertEqual(r.returncode, 0)

    def test_empty_and_absent(self):
        for data, expected in ((b'', b'""\n'), (b'abc', b'"abc"\n')):
            r = self.run_split('|', data=data)
            self.assertEqual((r.returncode, r.stdout), (0, expected))

    def test_unicode_and_escaped_newline(self):
        r = self.run_split('|', data='café|a\nb'.encode())
        self.assertEqual((r.returncode, r.stdout), (0, '"café"\n"a\\nb"\n'.encode()))

    def test_invalid(self):
        for args, data in ((('',), b'a'), ((',', '--maxsplit', '-2'), b'a'), ((',',), b'\xff')):
            r = self.run_split(*args, data=data)
            self.assertEqual((r.returncode, r.stdout), (2, b''))
