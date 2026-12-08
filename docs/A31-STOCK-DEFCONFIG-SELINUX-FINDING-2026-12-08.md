# A31 stock defconfig security finding — 8 December 2026

## Evidence

The pinned Samsung SM-A315F kernel source at
`Mouhamad10/SM-A315F@7094c6dc05cfe30576d0f01bf0109bcc1c369ed`
contains `arch/arm64/configs/a31_defconfig`.

The reviewed file declares:
- `CONFIG_SECURITY_SELINUX=y`
- `CONFIG_DEFAULT_SECURITY="selinux"`
- `CONFIG_SDP=y`
- `CONFIG_ALWAYS_PERMISSIVE=y`

The last setting is a release blocker. A kernel configuration that enables an always-permissive SELinux mode cannot be accepted as a secure daily-use baseline merely because SELinux itself is compiled in. This finding is source-level only; no kernel was compiled or booted.

## MIFASK changes

MIFASK now has a read-only auditor at `tools/audit_a31_defconfig.py` and unit tests at `tests/test_a31_defconfig_audit.py`. It checks the presence of SELinux, SDP, F2FS, AES and XTS settings, and flags `CONFIG_ALWAYS_PERMISSIVE` or `CONFIG_SECURITY_SELINUX_DISABLE` when enabled.

The default invocation reports findings without changing files or failing an evidence-collection run. `--enforce` returns nonzero when any finding exists. CI tests the auditor using synthetic configurations, including a permissive-mode regression case.

## Required follow-up

1. Do not edit the upstream stock defconfig in place or claim the stock configuration is secure.
2. Establish whether the permissive option is unconditional, build-time-only, or altered by the vendor build scripts; inspect Kconfig definitions and all config fragments.
3. Produce a separate, reviewed MIFASK config fragment only after understanding dependent Samsung security features and vendor expectations.
4. Compile and inspect the resulting kernel configuration, then validate enforcing SELinux on an exact SM-A315F without disabling SDP or breaking encrypted user data.

This static audit does not prove runtime SELinux enforcement, encryption, SDP, or boot compatibility. No device writes are authorized.
