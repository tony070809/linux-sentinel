
import sys
import unittest
import hashlib
import tempfile
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src" / "python")
)

from integrity_checker import calculate_sha256


class IntegrityCheckerTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_path = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_calculates_correct_sha256(self):
        test_file = self.test_path / "test.txt"
        content = b"Linux Sentinel test"
        test_file.write_bytes(content)

        expected = hashlib.sha256(content).hexdigest()
        result = calculate_sha256(str(test_file))

        self.assertEqual(result, expected)

    def test_detects_file_modification(self):
        test_file = self.test_path / "test.txt"
        test_file.write_text("Original content")

        original_hash = calculate_sha256(str(test_file))

        test_file.write_text("Modified content")

        modified_hash = calculate_sha256(str(test_file))

        self.assertNotEqual(original_hash, modified_hash)

    def test_handles_empty_file(self):
        test_file = self.test_path / "empty.txt"
        test_file.write_bytes(b"")

        expected = hashlib.sha256(b"").hexdigest()
        result = calculate_sha256(str(test_file))

        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
