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
        text = """sources:
  - name: Other
    reviewed_commit: 0123456789abcdef0123456789abcdef01234567
"""
        self.assertEqual(M.reviewed_pins(text), {})

    def test_rejects_short_or_non_hex_reviewed_pin_by_omitting_it(self):
        for pin in ("1234", "g" * 40, "0" * 39):
            with self.subTest(pin=pin):
                text = f"""sources:
  - name: UN1CA Android 16 / One UI 8 build system
    reviewed_commit: {pin}
"""
                self.assertNotIn(
                    "UN1CA Android 16 / One UI 8 build system",
                    M.reviewed_pins(text),
                )

    def test_accepts_full_observed_sha(self):
        value = "a" * 40
        self.assertEqual(M.validate_observed_sha(value, "UN1CA"), value)

    def test_rejects_abbreviated_or_malformed_observed_sha(self):
        for value in ("a" * 7, "g" * 40, "A" * 40, "a" * 41):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    M.validate_observed_sha(value, "UN1CA")

    def test_missing_known_source_is_not_silently_filled(self):
        text = """sources:
  - name: UN1CA Android 16 / One UI 8 build system
    reviewed_commit: 0123456789abcdef0123456789abcdef01234567
"""
        pins = M.reviewed_pins(text)
        self.assertEqual(len(pins), 1)
        self.assertNotIn("MT6768 Galaxy A31 porting kit", pins)
        self.assertNotIn("Historical Galaxy A31 LineageOS device tree", pins)
        self.assertNotIn("Samsung Galaxy A31 kernel", pins)

    def test_extracts_stock_kernel_pin(self):
        text = """sources:
  - name: Samsung Galaxy A31 kernel
    reviewed_commit: 3123456789abcdef0123456789abcdef01234567
"""
        self.assertEqual(
            M.reviewed_pins(text)["Samsung Galaxy A31 kernel"],
            "3123456789abcdef0123456789abcdef01234567",
        )


if __name__ == "__main__":
    unittest.main()
