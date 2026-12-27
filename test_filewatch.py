
import json
import tempfile
import unittest
from pathlib import Path

from filewatch import (
    hash_file,
    snapshot,
    create_baseline,
    check_changes
)


class test_filewatch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name) / "test_folder"
        self.folder.mkdir()

        self.baseline = Path(self.temp.name) / "baseline.json"

    def tearDown(self):
        self.temp.cleanup()

    def test_hash_file(self):
        file = self.folder / "file.txt"
        file.write_text("Hello")
        self.assertEqual(len(hash_file(file)), 64)

    def test_snapshot(self):
        (self.folder / "file1.txt").write_text("One")
        result = snapshot(self.folder)
        self.assertIn("file1.txt", result)

    def test_create_baseline(self):
        (self.folder / "file1.txt").write_text("Hello")
        create_baseline(self.folder, self.baseline)

        self.assertTrue(self.baseline.exists())

        with open(self.baseline, "r") as f:
            data = json.load(f)

        self.assertIn("file1.txt", data)

    def test_unchanged_file(self):
        (self.folder / "file1.txt").write_text("Hello")
        create_baseline(self.folder, self.baseline)

        result = check_changes(self.folder, self.baseline)

        self.assertEqual(result["unchanged"], ["file1.txt"])

    def test_added_file(self):
        (self.folder / "file1.txt").write_text("Hello")
        create_baseline(self.folder, self.baseline)

        (self.folder / "newfile.txt").write_text("New")

        result = check_changes(self.folder, self.baseline)

        self.assertEqual(result["added"], ["newfile.txt"])

    def test_modified_file(self):
        file = self.folder / "file1.txt"
        file.write_text("Hello")
        create_baseline(self.folder, self.baseline)

        file.write_text("Changed")

        result = check_changes(self.folder, self.baseline)

        self.assertEqual(result["modified"], ["file1.txt"])

    def test_deleted_file(self):
        file = self.folder / "file1.txt"
        file.write_text("Hello")
        create_baseline(self.folder, self.baseline)

        file.unlink()

        result = check_changes(self.folder, self.baseline)

        self.assertEqual(result["deleted"], ["file1.txt"])


if __name__ == "__main__":
    unittest.main()
