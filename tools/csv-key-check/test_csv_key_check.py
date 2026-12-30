import pathlib
import subprocess
import sys
import tempfile
import unittest


SCRIPT = pathlib.Path(__file__).with_name("csv_key_check.py")


def run(data, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=data, text=True, capture_output=True)


class CsvKeyCheckTests(unittest.TestCase):
    def test_unique_composite_keys(self):
        result = run("id,region\n1,east\n1,west\n", "id", "region")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))

    def test_reports_original_record_for_each_repeat(self):
        result = run("id,note\n1,first\n2,second\n1,third\n1,fourth\n", "id")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "record 4: duplicate of record 2\nrecord 5: duplicate of record 2\n")

    def test_quoted_newline_is_one_record(self):
        result = run('id,note\n"a\nb",x\n"a\nb",y\n', "id")
        self.assertEqual((result.returncode, result.stdout), (1, "record 3: duplicate of record 2\n"))

    def test_missing_column_and_ragged_row(self):
        missing = run("id\n1\n", "other")
        ragged = run("id,note\n1\n", "id")
        self.assertEqual(missing.returncode, 2)
        self.assertIn("missing column: other", missing.stderr)
        self.assertEqual(ragged.returncode, 2)
        self.assertIn("record 2: expected 2 fields, got 1", ragged.stderr)

    def test_empty_input_and_duplicate_header(self):
        self.assertEqual(run("", "id").returncode, 2)
        result = run("id,id\n1,2\n", "id")
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate names", result.stderr)

    def test_file_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "input.csv"
            path.write_text("id\n1\n1\n", encoding="utf-8")
            result = run("", "id", "--file", str(path))
            self.assertEqual((result.returncode, result.stdout), (1, "record 3: duplicate of record 2\n"))


if __name__ == "__main__":
    unittest.main()
