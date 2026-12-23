import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_head.py")


class HeadTests(unittest.TestCase):
    def run_tool(self, count, data):
        return subprocess.run([sys.executable, str(SCRIPT), str(count)], input=data, capture_output=True)

    def test_first_two_preserve_bytes(self):
        r = self.run_tool(2, b'{ "a": 1 }\n[2]\n"third"\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{ "a": 1 }\n[2]\n'))

    def test_missing_final_newline(self):
        r = self.run_tool(2, b'1')
        self.assertEqual((r.returncode, r.stdout), (0, b'1\n'))

    def test_zero_and_empty(self):
        self.assertEqual(self.run_tool(0, b'bad\n').stdout, b'')
        r = self.run_tool(5, b'')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_later_invalid_selected_record_no_output(self):
        r = self.run_tool(2, b'1\nbad\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_unselected_invalid_ignored(self):
        r = self.run_tool(1, b'1\nbad\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'1\n'))

    def test_bad_selected_input(self):
        for data in (b'\n', b'NaN\n', b'\xff\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(1, data).returncode, 0)

    def test_negative_count(self):
        self.assertNotEqual(self.run_tool(-1, b'1\n').returncode, 0)


if __name__ == "__main__":
    unittest.main()
