import importlib.util, unittest
from pathlib import Path
SPEC = importlib.util.spec_from_file_location("audit", Path(__file__).parents[1] / "tools" / "audit_upstream_readiness.py")
M = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)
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
        self.assertEqual(M.reviewed_pins("sources:\\n  - name: Other\\n    reviewed_commit: 0123456789abcdef0123456789abcdef01234567"), {})
if __name__ == "__main__": unittest.main()
