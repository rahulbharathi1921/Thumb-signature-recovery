import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from thumb_signature_recovery.application.use_cases import build_output_name


class ThumbSignatureRecoveryTests(unittest.TestCase):
    def test_build_output_name_uses_expected_pattern(self) -> None:
        self.assertEqual(build_output_name("cache", "png", 4, "png"), "cache_png_4.png")


if __name__ == "__main__":
    unittest.main()
