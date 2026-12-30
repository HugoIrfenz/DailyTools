import pathlib
import subprocess
import sys
import tempfile
import unittest


SCRIPT = pathlib.Path(__file__).with_name("jsonl_index.py")


def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)


class JsonlIndexTests(unittest.TestCase):
    def test_adds_physical_line_numbers(self):
        result = run('{"name":"A"}\n{"name":"B"}\n')
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, '{"name":"A","_line":1}\n{"name":"B","_line":2}\n', ""))

    def test_custom_field_and_unicode(self):
        result = run('{"name":"é"}\n', "--field", "source")
        self.assertEqual((result.returncode, result.stdout), (0, '{"name":"é","source":1}\n'))

    def test_rejects_existing_field_without_overwrite(self):
        result = run('{"_line":99}\n')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("line 1: field already exists", result.stderr)

    def test_rejects_invalid_json_nonobject_and_blank_line(self):
        for data, message in [('bad\n', "invalid JSON"), ('[]\n', "expected object"), ('\n', "invalid JSON")]:
            with self.subTest(data=data):
                result = run(data)
                self.assertEqual(result.returncode, 2)
                self.assertIn(message, result.stderr)

    def test_empty_input(self):
        result = run("")
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_file_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "input.jsonl"
            path.write_text('{"a":1}\n', encoding="utf-8")
            result = run("", str(path))
            self.assertEqual((result.returncode, result.stdout), (0, '{"a":1,"_line":1}\n'))


if __name__ == "__main__":
    unittest.main()
