
import sys
import unittest
import tempfile
import io
from pathlib import Path
from contextlib import redirect_stdout

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src" / "python")
)

from permission_auditor import audit_directory


class PermissionAuditorTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_path = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def run_audit(self):
        output = io.StringIO()

        with redirect_stdout(output):
            audit_directory(str(self.test_path))

        return output.getvalue()

    def test_detects_world_writable_file(self):
        test_file = self.test_path / "dangerous.txt"
        test_file.write_text("test")
        test_file.chmod(0o666)

        output = self.run_audit()

        self.assertIn("World-writable file", output)
        self.assertIn("dangerous.txt", output)

    def test_ignores_safe_file(self):
        test_file = self.test_path / "safe.txt"
        test_file.write_text("test")
        test_file.chmod(0o644)

        output = self.run_audit()

        self.assertNotIn("safe.txt", output)

    def test_detects_world_writable_directory(self):
        test_dir = self.test_path / "dangerous_dir"
        test_dir.mkdir()
        test_dir.chmod(0o777)

        output = self.run_audit()

        self.assertIn("World-writable directory", output)
        self.assertIn("dangerous_dir", output)


if __name__ == "__main__":
    unittest.main()
