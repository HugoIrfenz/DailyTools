import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
SCRIPT = Path(__file__).with_name("json_values.py")
class ValuesTests(unittest.TestCase):
    def run_cli(self, data, path="-"):
        return subprocess.run([sys.executable, SCRIPT, str(path)], input=data, capture_output=True)
    def test_nested_values_and_order(self):
        result = self.run_cli(b'{"b":[1,null],"a":"x\\ny"}')
        self.assertEqual((result.returncode, result.stdout), (0, b'[1, null]\n"x\\ny"\n'))
    def test_file_bom_and_empty_object(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_bytes(b"\xef\xbb\xbf{}")
            result = self.run_cli(b"", path)
        self.assertEqual((result.returncode, result.stdout), (0, b""))
    def test_invalid_inputs(self):
        for data in (b"[]", b'{"a":1,"a":2}', b'{"a":1e999}', b"{"):
            result = self.run_cli(data)
            self.assertEqual((result.returncode, result.stdout), (1, b""))
