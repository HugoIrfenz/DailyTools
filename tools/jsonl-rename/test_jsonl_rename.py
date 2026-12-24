import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("jsonl_rename.py")


class RenameTests(unittest.TestCase):
    def run_tool(self, data, args=("old", "new")):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, capture_output=True)

    def test_rename_preserves_position_and_nested_values(self):
        r = self.run_tool(b'{"a":1,"old":{"x":2},"z":3}\n')
        self.assertEqual((r.returncode, r.stdout), (0, b'{"a":1,"new":{"x":2},"z":3}\n'))

    def test_multiple_records_and_unicode(self):
        r = self.run_tool('{"old":"é"}\n{"old":null}\n'.encode())
        self.assertEqual((r.returncode, r.stdout), (0, '{"new":"é"}\n{"new":null}\n'.encode()))

    def test_empty_input(self):
        r = self.run_tool(b'')
        self.assertEqual((r.returncode, r.stdout), (0, b''))

    def test_late_collision_no_partial_output(self):
        r = self.run_tool(b'{"old":1}\n{"old":2,"new":3}\n')
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, b'')

    def test_bad_records(self):
        for data in (b'\n', b'[]\n', b'{}\n', b'{"old":NaN}\n', b'{"old":1,"old":2}\n', b'\xff\n'):
            with self.subTest(data=data):
                self.assertNotEqual(self.run_tool(data).returncode, 0)

    def test_same_names_rejected(self):
        self.assertNotEqual(self.run_tool(b'{"old":1}\n', ("old", "old")).returncode, 0)


if __name__ == "__main__":
    unittest.main()
