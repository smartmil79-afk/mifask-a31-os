import unittest
from tools.audit_a31_bringup_evidence import REQUIRED_README, REQUIRED_FACTS, audit

class A31BringupEvidenceTests(unittest.TestCase):
    def test_complete_evidence_passes(self):
        self.assertEqual(audit("\\n".join(REQUIRED_README), "\\n".join(REQUIRED_FACTS)), [])

    def test_missing_stock_baseline_fails(self):
        readme = "\\n".join(x for x in REQUIRED_README if x != "A315FXXS5DXB1")
        self.assertTrue(any("A315FXXS5DXB1" in x for x in audit(readme, "\\n".join(REQUIRED_FACTS))))

    def test_missing_sdp_requirement_fails(self):
        facts = "\\n".join(x for x in REQUIRED_FACTS if x != "`CONFIG_FSCRYPT_SDP`")
        self.assertTrue(any("CONFIG_FSCRYPT_SDP" in x for x in audit("\\n".join(REQUIRED_README), facts)))

    def test_missing_dtbo_evidence_fails(self):
        facts = "\\n".join(x for x in REQUIRED_FACTS if x != "`dtbo` partition")
        self.assertTrue(any("dtbo" in x for x in audit("\\n".join(REQUIRED_README), facts)))

if __name__ == "__main__":
    unittest.main()
