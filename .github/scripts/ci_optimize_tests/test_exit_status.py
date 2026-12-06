"""Exit status contract for malformed input."""
from __future__ import annotations

import os
import unittest

from .test_cli import run_cli


class ExitStatusTests(unittest.TestCase):
    def test_malformed_input_exits_two_with_prefix(self) -> None:
        result = run_cli("local", "--input", os.devnull)
        self.assertEqual(result.returncode, 2)
        self.assertIn("ci-optimize", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
