import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_tail.py")


class TailTests(unittest.TestCase):
    def run_tool(self, count, data):
        return subprocess.run([sys.executable, str(SCRIPT), str(count)], input=data, capture_output=True)

    def test_last_two_preserve_bytes(self):
        r = self.run_tool(2, b'1\n{ "a": 2 }\n[3]\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{ "a": 2 }\n[3]\n'))

    def test_missing_final_newline(self):
        self.assertEqual(self.run_tool(1, b'1\n2').stdout, b'2\n')

    def test_zero_and_empty(self):
        self.assertEqual((self.run_tool(0, b'1\n').returncode, self.run_tool(0, b'1\n').stdout), (0, b''))
        self.assertEqual(self.run_tool(3, b'').stdout, b'')

    def test_invalid_earlier_record_rejected_without_output(self):
        r = self.run_tool(1, b'bad\n1\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_bad_input(self):
        for data in (b'\n', b'NaN\n', b'\xff\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(1, data).returncode, 0)

    def test_negative_count(self):
        self.assertNotEqual(self.run_tool(-1, b'1\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
