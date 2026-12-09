import unittest
from pathlib import Path
import yaml


ROOT = Path(__file__).resolve().parents[1]


class VendorCompatibilityGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = yaml.safe_load(
            (ROOT / "device/a31/target-contract.yml").read_text(encoding="utf-8")
        )["evidence"]["vendor_compatibility"]

    def test_cross_variant_kernel_modules_are_never_approved(self):
        self.assertEqual(self.contract["image_label_reported"], "SM-A315F")
        self.assertEqual(self.contract["module_fingerprint_reported"], "SM-A315G")
        self.assertEqual(self.contract["affected_partitions"], ["vendor_dlkm", "odm_dlkm"])
        self.assertFalse(self.contract["cross_variant_module_reuse_allowed"])

    def test_upstream_fingerprint_claim_is_not_local_byte_verification(self):
        self.assertEqual(
            self.contract["evidence_status"],
            "upstream-report-not-locally-byte-verified",
        )

    def test_vndk_apex_presence_does_not_claim_runtime_compatibility(self):
        self.assertEqual(self.contract["system_sdk_reported"], 37)
        self.assertEqual(self.contract["vendor_vndk_reported"], 31)
        self.assertEqual(self.contract["sdk_vndk_gap"], 6)
        self.assertTrue(self.contract["matching_vndk_apex_reported_present"])
        self.assertFalse(self.contract["elf_namespace_runtime_compatibility_verified"])

    def test_no_physical_boot_is_claimed(self):
        self.assertFalse(self.contract["physical_device_boot_verified"])


if __name__ == "__main__":
    unittest.main()
