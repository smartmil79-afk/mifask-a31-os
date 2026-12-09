import unittest
from tools.verify_upstream_device_facts import audit_bytes, git_blob_sha1

class UpstreamDeviceFactsPinTests(unittest.TestCase):
    def setUp(self):
        self.data = (
            "A315FXXS5DXB1 0xd7b7ab1e `dtbo` inlinecrypt FSCRYPT_SDP "
            "S2MU106 Trustonic keydata keyrefuge"
        ).encode()

    def test_git_blob_hash_matches_git_object_format(self):
        self.assertEqual(git_blob_sha1(b"test\\n"), "9daeafb9864cf43055ae93beb0afd6c7d144bfa4")
        self.assertEqual(len(git_blob_sha1(self.data)), 40)
        self.assertEqual(audit_bytes(self.data, git_blob_sha1(self.data)), [])

    def test_changed_document_fails_immutable_pin(self):
        self.assertTrue(any("SHA mismatch" in item for item in audit_bytes(self.data + b"changed", git_blob_sha1(self.data))))

    def test_missing_sdp_or_boot_marker_fails(self):
        altered = self.data.replace(b"FSCRYPT_SDP", b"NO_SDP")
        self.assertTrue(any("FSCRYPT_SDP" in item for item in audit_bytes(altered, git_blob_sha1(altered))))

    def test_malformed_pin_fails(self):
        self.assertTrue(audit_bytes(self.data, "short"))

if __name__ == "__main__":
    unittest.main()
