import unittest
from tools.audit_a31_defconfig import audit


class DefconfigAuditTests(unittest.TestCase):
    def test_secure_required_profile_passes(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_F2FS_FS=y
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
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_F2FS_FS=y
CONFIG_ALWAYS_PERMISSIVE=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_ALWAYS_PERMISSIVE" in item[1] for item in findings))

    def test_selinux_development_mode_requires_enforcement_evidence(self):
        config = """\nCONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SECURITY_SELINUX_DEVELOP=y
CONFIG_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_F2FS_FS=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_SECURITY_SELINUX_DEVELOP" in item[1] for item in findings))

    def test_missing_sdp_and_inline_crypto_are_errors(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_CRYPTO_AES=y
CONFIG_F2FS_FS=y
"""
        findings = audit(config)
        messages = " ".join(item[1] for item in findings)
        self.assertIn("CONFIG_SDP", messages)
        self.assertIn("CONFIG_CRYPTO_XTS", messages)
        self.assertIn("CONFIG_BLK_INLINE_ENCRYPTION", messages)
        self.assertIn("CONFIG_F2FS_FS_ENCRYPTION", messages)

    def test_selinux_default_must_be_explicit(self):
        config = """
CONFIG_SECURITY_SELINUX=y
CONFIG_SDP=y
CONFIG_CRYPTO_AES=y
CONFIG_CRYPTO_XTS=y
CONFIG_F2FS_FS=y
"""
        findings = audit(config)
        self.assertTrue(any("CONFIG_DEFAULT_SECURITY" in item[1] for item in findings))


if __name__ == "__main__":
    unittest.main()
