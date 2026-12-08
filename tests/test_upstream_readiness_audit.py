import importlib.util, unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "audit", Path(__file__).parents[1] / "tools" / "audit_upstream_readiness.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


class ReviewedPinTests(unittest.TestCase):
    def test_extracts_known_pins(self):
        text = """sources:
  - name: UN1CA Android 16 / One UI 8 build system
    reviewed_commit: 0123456789abcdef0123456789abcdef01234567
  - name: MT6768 Galaxy A31 porting kit
    reviewed_commit: 1123456789abcdef0123456789abcdef01234567
  - name: Historical Galaxy A31 LineageOS device tree
    reviewed_commit: 2123456789abcdef0123456789abcdef01234567
"""
        self.assertEqual(len(M.reviewed_pins(text)), 3)

    def test_ignores_unrelated_sources(self):
        self.assertEqual(
            M.reviewed_pins(
                "sources:\\n  - name: Other\\n"
                "    reviewed_commit: 0123456789abcdef0123456789abcdef01234567"
            ),
            {},
        )

    def test_rejects_short_or_non_hex_reviewed_pin_by_omitting_it(self):
        for pin in ("1234", "g" * 40, "0" * 39):
            with self.subTest(pin=pin):
                text = (
                    "sources:\\n  - name: UN1CA Android 16 / One UI 8 build system\\n"
                    f"    reviewed_commit: {pin}\\n"
                )
                self.assertNotIn(
                    "UN1CA Android 16 / One UI 8 build system",
                    M.reviewed_pins(text),
                )

    def test_missing_known_source_is_not_silently_filled(self):
        text = (
            "sources:\\n  - name: UN1CA Android 16 / One UI 8 build system\\n"
            "    reviewed_commit: 0123456789abcdef0123456789abcdef01234567\\n"
        )
        pins = M.reviewed_pins(text)
        self.assertEqual(len(pins), 1)
        self.assertNotIn("MT6768 Galaxy A31 porting kit", pins)
        self.assertNotIn("Historical Galaxy A31 LineageOS device tree", pins)


if __name__ == "__main__":
    unittest.main()
