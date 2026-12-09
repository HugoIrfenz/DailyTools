import pathlib
import subprocess
import sys
import unittest
import uuid

SCRIPT = pathlib.Path(__file__).with_name("uuid_generate.py")

class Tests(unittest.TestCase):
    def test_default(self):
        r = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.decode().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertEqual(str(uuid.UUID(lines[0])), lines[0])
        self.assertEqual(uuid.UUID(lines[0]).version, 4)

    def test_batch(self):
        r = subprocess.run([sys.executable, str(SCRIPT), '--count', '100'], capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.decode().splitlines()
        self.assertEqual(len(lines), 100)
        self.assertEqual(len(set(lines)), 100)
        for line in lines:
            value = uuid.UUID(line)
            self.assertEqual(str(value), line)
            self.assertEqual(value.version, 4)
            self.assertEqual(value.variant, uuid.RFC_4122)

    def test_invalid_counts(self):
        for count in ('0', '-1', '10001', 'abc'):
            r = subprocess.run([sys.executable, str(SCRIPT), '--count', count], capture_output=True)
            self.assertEqual((r.returncode, r.stdout), (2, b''))
