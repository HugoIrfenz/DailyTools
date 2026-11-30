import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("hex_codec.py")
class CLITests(unittest.TestCase):
    def run_cli(self, *args, payload=b""):
        return subprocess.run([sys.executable, SCRIPT, *args], input=payload, capture_output=True)

    def test_binary_roundtrip_and_whitespace(self):
        data = bytes(range(256))
        result = self.run_cli("encode", "-", payload=data)
        self.assertEqual(result.returncode, 0)
        decoded = self.run_cli("decode", "-", payload=result.stdout)
        self.assertEqual((decoded.returncode, decoded.stdout), (0, data))
        self.assertEqual(self.run_cli("decode", "-", payload=b"48 69\r\n").stdout, b"Hi")
    def test_file_and_empty_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.bin"
            path.write_bytes(b"Hi")
            result = self.run_cli("encode", str(path))
        self.assertEqual((result.returncode, result.stdout), (0, b"4869\n"))
        self.assertEqual(self.run_cli("decode", "-", payload=b"").stdout, b"")
    def test_invalid_hex(self):
        for payload in (b"0", b"gg", b"0 1", b"\xff"):
            result = self.run_cli("decode", "-", payload=payload)
            self.assertEqual((result.returncode, result.stdout), (1, b""))

