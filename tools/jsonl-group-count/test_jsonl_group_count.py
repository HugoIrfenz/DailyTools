import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_group_count.py")


class GroupCountTests(unittest.TestCase):
    def run_tool(self, data):
        return subprocess.run([sys.executable, str(SCRIPT), "kind"], input=data, capture_output=True)

    def test_counts_in_first_seen_order(self):
        r = self.run_tool(b'{"kind":"b"}\n{"kind":"a"}\n{"kind":"b"}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"value":"b","count":2}\n{"value":"a","count":1}\n'))

    def test_type_distinction(self):
        r = self.run_tool(b'{"kind":true}\n{"kind":1}\n{"kind":1.0}\n{"kind":null}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"value":true,"count":1}\n{"value":1,"count":1}\n{"value":1.0,"count":1}\n{"value":null,"count":1}\n'))

    def test_empty_input(self):
        r = self.run_tool(b'')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_late_error_has_no_output(self):
        r = self.run_tool(b'{"kind":"a"}\n{}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_invalid_records(self):
        for data in (b'\n', b'[]\n', b'{"kind":[]}\n', b'{"kind":NaN}\n', b'{"kind":1,"kind":2}\n', b'\xff'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
