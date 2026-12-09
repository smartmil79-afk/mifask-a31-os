import unittest
from tools.audit_a31_defconfig import audit


class DefconfigAuditTests(unittest.TestCase):
    def test_secure_required_profile_passes(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
# CONFIG_ALWAYS_PERMISSIVE is not set
# CONFIG_SECURITY_SELINUX_DEVELOP is not set
# CONFIG_SECURITY_SELINUX_DISABLE is not set
"""
        self.assertEqual(audit(config), [])

    def test_permissive_mode_is_blocker(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
CONFIG_ALWAYS_PERMISSIVE=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_ALWAYS_PERMISSIVE" in item[1] for item in findings))

    def test_selinux_development_mode_requires_enforcement_evidence(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SECURITY_SELINUX_DEVELOP=y
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_SECURITY_SELINUX_DEVELOP" in item[1] for item in findings))

    def test_missing_sdp_and_encryption_features_are_errors(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_CRYPTO_AES=y
CONFIG_F2FS_FS=y
"""
        findings = audit(config)
        messages = " ".join(item[1] for item in findings)
        for key in ("CONFIG_SDP", "CONFIG_FSCRYPT_SDP", "CONFIG_CRYPTO_XTS",
                    "CONFIG_BLK_INLINE_ENCRYPTION", "CONFIG_MMC_CRYPTO_LEGACY",
                    "CONFIG_F2FS_FS_ENCRYPTION"):
            self.assertIn(key, messages)

    def test_conflicting_duplicate_permissive_assignment_is_blocker(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
CONFIG_ALWAYS_PERMISSIVE=y
# CONFIG_ALWAYS_PERMISSIVE is not set
"""
        findings = audit(config)
        self.assertTrue(any("ambiguous duplicate assignment: CONFIG_ALWAYS_PERMISSIVE" in item[1]
                            for item in findings))

    def test_duplicate_required_symbol_is_blocker_even_when_values_match(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
CONFIG_SDP=y
"""
        findings = audit(config)
        self.assertTrue(any("ambiguous duplicate assignment: CONFIG_SDP" in item[1]
                            for item in findings))

    def test_selinux_default_must_be_explicit(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_SDP=y
CONFIG_FSCRYPT_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_BLK_INLINE_ENCRYPTION=y
CONFIG_MMC_CRYPTO_LEGACY=y
CONFIG_F2FS_FS=y
CONFIG_F2FS_FS_ENCRYPTION=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_DEFAULT_SECURITY" in item[1] for item in findings))


    def test_pinned_stock_selinux_excerpt_remains_a_release_blocker(self):
        from pathlib import Path
        fixture = Path(__file__).parent / "fixtures" / "a31-stock-selinux-defconfig.txt"
        findings = audit(fixture.read_text(encoding="utf-8"))
        messages = " ".join(message for _, message in findings)
        self.assertIn("unsafe setting enabled: CONFIG_ALWAYS_PERMISSIVE=y", messages)
        self.assertIn("CONFIG_SECURITY_SELINUX_DEVELOP", messages)
        self.assertEqual(
            [level for level, message in findings if "CONFIG_ALWAYS_PERMISSIVE" in message],
            ["BLOCKER"],
        )


if __name__ == "__main__":
    unittest.main()
