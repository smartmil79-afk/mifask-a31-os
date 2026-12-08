# Engineering run — source-readiness recovery and upstream evidence (2026-12-08)

## Work verified

The stock-kernel source pin was added to the reviewed-pin drift auditor and source-readiness workflow. The first workflow execution exposed a shell continuation defect: the tree SHA argument line had an extra trailing backslash, so the following kernel SHA argument was not passed to argparse.

- Failed source-readiness run #16: [48152189149](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48152189149)
- Failure was isolated to the compare step; the upstream checkout and four-source inspection completed successfully.
- The shell continuation was corrected in commit `de5e0765005e9dda7da54af555544e5b4112c1af`.
- Corrected source-readiness run #17: [48152224931](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48152224931) — success.
- Main project validation run #126: [48152339687](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48152339687) — success. All listed device profile, target contract, kernel/SELinux auditor and pinned Samsung source checks passed.
- Source-readiness artifact: `a31-rom-source-readiness`, 872 bytes; SHA-256 `ee7ee6e59febf650639f79e103215720275af6ebf82b6841333a8f226346a95d`.

## Four-source pin comparison

The corrected workflow fetched the following exact branch heads and compared them with the reviewed manifest. All four matched:

| Source | Branch | Observed SHA | Result |
|---|---|---|---|
| UN1CA | `sixteen` | `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439` | MATCH |
| MT6768 A31 kit | `main` | `7de4b276072cc44261bd154a9daf788084013523` | MATCH |
| Historical A31 tree | `thirteen` | `d6b9aefcc5799a78c5f25704663eb48fbb80411a` | MATCH |
| SM-A315F kernel | `A315FXXS5DXB1` | `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5` | MATCH |

A match means only that the branch head equals the reviewed source pin. It is not proof that a kernel compiles, a target integrates, or a device boots.

## New upstream risk boundaries retained

- MT6768 porting-kit draft PR #14 distinguishes the stock A315F 4.14.186 source from an operator-reported 4.14.357/BPF 5.15 OpenWrt candidate. The latter is OpenWrt-only and is not Android-device validated; do not substitute it for the stock Android baseline.
- Draft PR #13 reports an EROFS release labelled A315F whose `vendor_dlkm` and `odm_dlkm` fingerprints identify A315G. It remains a cross-variant risk and is not approved for MIFASK integration.
- Draft PR #18 concerns GSI intake/provenance and compatibility tooling. Successful static/host-side GSI checks are not a complete One UI target or a physical boot result.
- The historical Android 13 tree still requires proprietary vendor makefiles and has a DVG8 blob-list baseline, not the recorded DXB1 baseline.

## Build decision

UN1CA still has no `target/a31` files in the inspected commit. Its readiness workflow reports ROM build eligibility **CLOSED**. No ROM build was started and no ROM artifact exists.

Outstanding evidence gates:
1. Exact authorized SM-A315F stock AP package and CSC for read-only partition/boot-chain inspection.
2. Image-level DXB1 proprietary dependency mapping; do not reuse DVG8 extraction list without comparison.
3. Verified DTB/DTBO, boot header, AVB/vbmeta and dynamic partition metadata.
4. Reproducible stock 4.14.186 kernel recipe with immutable compiler/toolchain and exact defconfig.
5. Complete Android 16 A31 target, dependency/license review, and exact-device physical validation.

No proprietary firmware, secrets, or personal data were added. No flashing, partition formatting, bootloader/recovery modification, or release publication was performed or enabled.
