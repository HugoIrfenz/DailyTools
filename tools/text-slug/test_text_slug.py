import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("text_slug.py")


class SlugTests(unittest.TestCase):
    def run_tool(self, data, args=()):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_spaces_punctuation_and_case(self):
        r = self.run_tool(b'Hello, World! 2026\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'hello-world-2026\n'))

    def test_accents(self):
        self.assertEqual(self.run_tool('Crème brûlée\n'.encode()).stdout, b'creme-brulee\n')

    def test_multiple_lines_and_crlf(self):
        self.assertEqual(self.run_tool(b'A B\r\nC D\n').stdout, b'a-b\nc-d\n')

    def test_empty_slug_rejected_without_partial_output(self):
        r = self.run_tool(b'Good\n\xe4\xb8\xad\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_allow_empty_and_invalid_utf8(self):
        self.assertEqual(self.run_tool('中\n'.encode(), ('--allow-empty',)).stdout, b'\n')
        self.assertNotEqual(self.run_tool(b'\xff\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
