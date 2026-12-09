import unittest
from tools.audit_a31_bringup_evidence import REQUIRED_README, REQUIRED_FACTS, REQUIRED_KERNEL_CONFIG, audit

class A31BringupEvidenceTests(unittest.TestCase):
    def fixture(self):
        return "\\n".join(REQUIRED_README), "\\n".join(REQUIRED_FACTS), "\\n".join(REQUIRED_KERNEL_CONFIG)

    def test_complete_evidence_passes(self):
        self.assertEqual(audit(*self.fixture()), [])

    def test_missing_stock_baseline_fails(self):
        readme, facts, config = self.fixture()
        readme = "\\n".join(x for x in REQUIRED_README if x != "A315FXXS5DXB1")
        self.assertTrue(any("A315FXXS5DXB1" in x for x in audit(readme, facts, config)))

    def test_missing_sdp_kernel_option_fails(self):
        readme, facts, config = self.fixture()
        config = "\\n".join(x for x in REQUIRED_KERNEL_CONFIG if x != "CONFIG_FSCRYPT_SDP=y")
        self.assertTrue(any("CONFIG_FSCRYPT_SDP=y" in x for x in audit(readme, facts, config)))

    def test_missing_dtbo_evidence_fails(self):
        readme, facts, config = self.fixture()
        facts = "\\n".join(x for x in REQUIRED_FACTS if x != "`dtbo` partition")
        self.assertTrue(any("dtbo" in x for x in audit(readme, facts, config)))

    def test_kernel_config_is_checked_separately_from_device_facts(self):
        readme, facts, config = self.fixture()
        self.assertFalse(any("CONFIG_SDP" in x for x in audit(readme, facts, config)))

if __name__ == "__main__":
    unittest.main()
