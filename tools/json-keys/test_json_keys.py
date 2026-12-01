import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("json_keys.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_order_sort_and_escaped_keys(self):
        data = b'{"b":1,"a\\n":2}'
        self.assertEqual(self.run_cli("-", payload=data).stdout, b'"b"\n"a\\n"\n')
        self.assertEqual(self.run_cli("-", "--sort", payload=data).stdout, b'"a\\n"\n"b"\n')
    def test_file_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_bytes(b'\xef\xbb\xbf{"x":null}')
            result = self.run_cli(str(path))
        self.assertEqual((result.returncode, result.stdout), (0, b'"x"\n'))
    def test_invalid_and_duplicate_keys(self):
        for data in (b"[]", b'{"x":{"a":1,"a":2}}', b'{"a":NaN}', b"{"):
            result = self.run_cli("-", payload=data)
            self.assertEqual((result.returncode, result.stdout), (1, b""))

