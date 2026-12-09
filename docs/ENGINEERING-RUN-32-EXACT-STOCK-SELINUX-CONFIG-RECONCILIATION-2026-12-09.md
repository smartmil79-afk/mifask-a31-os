# Engineering Run 32 — exact stock SELinux config and build-gate reconciliation

**Review date:** 9 December 2026  
**Target:** Samsung Galaxy A31 SM-A315F / MT6768  
**Scope:** Read-only inspection of pinned upstream source; CI regression coverage only. No kernel or firmware changes.

## Direct source evidence

Fetched `arch/arm64/configs/a31_defconfig` from
`Mouhamad10/SM-A315F@7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
The relevant lines are:

```
CONFIG_SECURITY_SELINUX=y
CONFIG_SECURITY_SELINUX_DEVELOP=y
CONFIG_DEFAULT_SECURITY_SELINUX=y
CONFIG_DEFAULT_SECURITY="selinux"
CONFIG_SDP=y
# CONFIG_ALWAYS_ENFORCE is not set
CONFIG_ALWAYS_PERMISSIVE=y
```

The crucial distinction is that the defconfig does **not** enable the Kconfig symbol
`CONFIG_ALWAYS_ENFORCE`; it explicitly enables `CONFIG_ALWAYS_PERMISSIVE`.
These are not interchangeable settings. The stock configuration therefore remains
a security release blocker absent verified production build evidence.

Fetched `security/selinux/Makefile` at the same immutable commit. It adds
`-DCONFIG_ALWAYS_ENFORCE=true` only when all four conditions match:
`SEC_BUILD_OPTION_VTS=false`, `TARGET_BUILD_VARIANT=user`,
`SEC_BUILD_OPTION_PRODUCT_SHIP=true`, and
`SEC_BUILD_OPTION_SELINUX_ENFORCE=true`.

This is a conditional compiler flag, not proof that the actual Android build
invocation supplies those values, that the relevant compilation unit receives the
flag, or that runtime SELinux is enforcing. The existing Makefile auditor checks
the nesting of these guards only. It does not reconcile the defconfig symbol with
the effective preprocessor state or inspect a real build log.

## Engineering change

Added `tests/fixtures/a31-stock-selinux-defconfig.txt`, a minimal, clearly
labelled read-only excerpt of the exact pinned source, and a regression test that
runs the existing defconfig auditor against it. The test asserts that
`CONFIG_ALWAYS_PERMISSIVE=y` remains a BLOCKER and development mode remains a
review finding. This prevents synthetic "secure config" tests from obscuring the
actual stock baseline.

The fixture is not a complete defconfig and must never be used as a build input.

## Upstream and repository review

- MIFASK `upstream-sources.yml` pins Samsung kernel source at the same 40-character
  SHA above and the A31 evidence revision separately from the moving MT6768 main.
- MT6768 kit comparison remains 8 commits ahead / 0 behind the immutable A31
  evidence commit; the two changed paths are the kernel workflow and README.
- UN1CA `sixteen` has no verified A31 target.
- MIFASK open issues: none; open pull requests: none.
- Previous completed CI run 48332547036 passed its sole validation job; no artifacts
  were attached. Run 48320270118 likewise passed and had no artifacts. These are
  metadata/source audits, not kernel builds.

## Safe next steps and blockers

1. Inspect the actual Android build scripts and environment that set all four
   Samsung SELinux build variables; do not assume the Makefile guard is active.
2. When a legitimate, reproducible build environment exists, capture compiler
   command lines and preprocessor output for the SELinux objects; inspect the
   effective generated configuration.
3. Keep any production configuration separate from the immutable stock defconfig.
   Review interactions with Samsung policy, SDP, fscrypt and vendor expectations
   before changing any symbols.
4. Require exact SM-A315F runtime evidence for enforcing SELinux, policy load,
   SDP and encrypted userdata. No user data is to be modified.

The authorized DXB1 AP and CSC firmware bytes remain unavailable for local
read-only image verification. Therefore boot/DTB/DTBO/vbmeta, partition geometry,
Vendor/ODM dependency mapping and firmware-derived build inputs remain unverified.
No kernel compilation, complete Android 16 ROM build or physical boot is claimed.
No flashing, partition formatting, bootloader/recovery modification or release
publication is enabled.
