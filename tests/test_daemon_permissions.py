import tempfile
import unittest
from pathlib import Path

from scripts.run_daemon import _ensure_private_dir


class DaemonPermissionTests(unittest.TestCase):
    def test_private_directory_is_hardened_even_when_it_exists(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "runtime"
            path.mkdir(mode=0o755)
            _ensure_private_dir(path)
            self.assertEqual(path.stat().st_mode & 0o777, 0o700)

if __name__ == "__main__":
    unittest.main()
