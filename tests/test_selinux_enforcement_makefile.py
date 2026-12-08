import unittest

from tools.audit_selinux_enforcement_makefile import audit


VALID = """ifeq ($(SEC_BUILD_OPTION_VTS),false)
ifeq ($(TARGET_BUILD_VARIANT), user)
ifeq ($(SEC_BUILD_OPTION_PRODUCT_SHIP), true)
ifeq ($(SEC_BUILD_OPTION_SELINUX_ENFORCE),true)
ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true
endif
endif
endif
endif
"""


class ProductionEnforcementMakefileTests(unittest.TestCase):
    def test_accepts_exact_production_guard(self):
        self.assertEqual(audit(VALID), [])

    def test_rejects_missing_vts_guard(self):
        text = VALID.replace("ifeq ($(SEC_BUILD_OPTION_VTS),false)\n", "", 1)
        self.assertTrue(any(level == "BLOCKER" for level, _ in audit(text)))

    def test_rejects_non_user_build_variant(self):
        text = VALID.replace("ifeq ($(TARGET_BUILD_VARIANT), user)", "ifeq ($(TARGET_BUILD_VARIANT), eng)")
        self.assertTrue(any(level == "BLOCKER" for level, _ in audit(text)))

    def test_rejects_missing_definition(self):
        text = VALID.replace("ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true\n", "")
        self.assertTrue(any("definition not found" in message for _, message in audit(text)))

    def test_rejects_duplicate_definition(self):
        text = VALID.replace("ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true\n",
                             "ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true\n"
                             "ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true\n")
        self.assertTrue(any("expected exactly one" in message for _, message in audit(text)))


if __name__ == "__main__":
    unittest.main()
