# ROM integration readiness — 2026-12-07

## Decision: integration is blocked at the upstream target layer

The A31-specific porting kit is relevant device research, but it is not itself a One UI ROM source tree. Its own getting-started guide describes manually dispatched workflows for boot-log triage, GSI normalization/packaging, and kernel packaging. The GSI workflow packages an image supplied by the operator; it does not port or prove that the image boots.

The linked UN1CA source is a generic Samsung One UI build system. The reviewed `sixteen` branch does not expose a verified `target/a31` configuration. SM-A315F is not in the public supported-device list. Do not treat UN1CA as an A31-ready build.

## Relevant A31 technical baseline

- Device: Samsung SM-A315F, MT6768.
- Recorded stock vendor baseline: A315FXXS5DXB1, Android 12.
- Stock kernel reference: 4.14.186.
- Historical A31 tree: Android 13 reference only; BoardConfig selects `a31_defconfig` and includes `vendor/samsung/a31/BoardConfigVendor.mk`.
- Historical proprietary-files manifest identifies A315FXXU1DVG8, which does not match DXB1. It is not an approved DXB1 extraction recipe.
- Upstream notes describe boot image header v2 and DT table/DTBO relationship; exact target firmware images must be inspected before asserting boot metadata.
- The 4.19.325 experimental kernel has unresolved thermal sysrst cooler instability and is not a release candidate.

## Important static encryption evidence — 9 December 2026

The pinned stock kernel `a31_defconfig` contains F2FS, fscrypt, inline encryption, block inline encryption and generic TEE configuration. It has `CONFIG_DM_DEFAULT_KEY` disabled and `CONFIG_TEEGRIS_TEE_SUPPORT` disabled.

These are configuration observations only. They do not establish runtime Samsung SDP keydata/keyrefuge compatibility, preservation of existing encrypted userdata, or successful access to user data after an OS change. Generic `CONFIG_TEE` must not be treated as proof of TEEgris support. Do not enable DM default-key or alter fstab without matching stock firmware and runtime evidence.

## Cross-variant vendor warning — 9 December 2026

Open draft PR #13 in the MT6768 porting kit reports that an image labelled SM-A315F has `vendor_dlkm` and `odm_dlkm` fingerprints identifying SM-A315G. Treat those modules as cross-variant and high risk. Do not use them as A315F donors. The PR's System EROFS build and static audits do not constitute a physical A315F boot result; the PR remains draft and explicitly lists runtime compatibility and hardware validation as unresolved.

## Additional upstream A31 bring-up evidence — 9 December 2026

A fresh review of the MT6768 porting-kit README and its `docs/01-device-facts.md` on the `main` branch adds device-specific information that should not be conflated with the older LineageOS tree or generic GSI workflow:

- The kit maintainer describes historical One UI 8 / Android 16 bring-up on the stock Android 12 A315FXXS5DXB1 vendor. This is meaningful upstream bring-up evidence, but the README does not by itself provide MIFASK with an independently reproduced, immutable end-to-end ROM build recipe or a physical validation record.
- The same README describes its GSI Port Engine as a separate system-image-only pipeline. Its EROFS artifacts are not full firmware packages and are not evidence of an A31 physical boot.
- The kit's 29-patch 4.19.325-cip kernel stack is based on a separate Xiaomi `fire` source tree. It must not be transplanted onto the Samsung stock 4.14.186 baseline. The stock Samsung kernel and experimental 4.19 port are distinct engineering tracks.
- The kit's device-facts document reports Android boot header v2, 2048-byte pages, an Android DT table in boot and a separate dtbo partition. It also reports a stock DTB/DTBO symbol relationship. These are upstream-documented facts, not yet independently confirmed by MIFASK from locally acquired DXB1 AP bytes.
- The same document reports /data as F2FS with inlinecrypt and AES-256-XTS/AES-256-CTS v1 file encryption, plus Samsung SDP partitions /keydata and /keyrefuge. It lists `CONFIG_MMC_CRYPTO_LEGACY`, `CONFIG_FSCRYPT_SDP`, `CONFIG_SDP`, and `CONFIG_FS_ENCRYPTION_INLINE_CRYPT` as kernel requirements.
- The pinned Samsung defconfig was checked directly at commit `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`: `CONFIG_MMC_CRYPTO_LEGACY=y`, `CONFIG_FSCRYPT_SDP=y`, `CONFIG_SDP=y`, `CONFIG_BLK_INLINE_ENCRYPTION=y`, `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`, and F2FS encryption are present. `CONFIG_TEE=y` is present, while `CONFIG_TEEGRIS_TEE_SUPPORT` is disabled. The porting kit identifies the A31 TEE as Trustonic TEE 410 (t-base), so generic TEE and TEEgris must not be treated as equivalent.

MIFASK has strengthened its static defconfig auditor to require `CONFIG_FSCRYPT_SDP` and `CONFIG_MMC_CRYPTO_LEGACY` in addition to the existing F2FS, fscrypt and inline-encryption checks. The audit remains static: it does not prove the Trustonic service chain, key migration, runtime SDP behavior, or preservation of existing encrypted userdata.

The UN1CA branch inspection still finds no expected `target/a31` directory and the public supported-device list does not list SM-A315F. This narrow finding does not negate the porting-kit maintainer's report of historical One UI 8 bring-up; it means MIFASK has not yet verified a reusable, complete target/build recipe within the reviewed UN1CA branch.

## Work required before an Android 16 ROM build

1. Obtain the lawful, exact SM-A315F stock AP package for the user's CSC and verify its bytes locally. External artifact metadata is not local image inspection.
2. Inspect boot header, kernel/ramdisk, DTB/DTBO, vbmeta/AVB, super and partition metadata.
3. Reconcile DXB1 Vendor/ODM files with the historical DVG8 proprietary manifest using exact file-level provenance; do not copy unverified blobs.
4. Complete Android 16 userspace/vendor compatibility design, including VNDK, VINTF, SELinux, kernel interfaces and proprietary dependencies.
5. Preserve and validate F2FS, fscrypt, inline encryption and Samsung SDP semantics; static Kconfig checks are not runtime proof.
6. Review all source and binary redistribution licenses.
7. Only then create a reproducible build pipeline that records exact source SHAs, toolchain digests, logs and artifact hashes.
8. Require physical validation on the exact SM-A315F before any bootability or release claim.

## Current status

- A31-specific Android 16 ROM target integrated: no.
- UN1CA A31 target verified: no.
- Exact DXB1 AP/Vendor bytes locally inspected: no.
- Reproducible stock kernel build demonstrated: no.
- Android 16 ROM build executed: no.
- ROM image produced: no.
- Physical SM-A315F boot tested: no.

Safe next action: obtain the authorized exact stock AP firmware package and CSC evidence for read-only inspection. Keep proprietary images outside the public repository.

See [Engineering run 17 — encryption configuration and donor compatibility review](ENGINEERING-RUN-17-ENCRYPTION-AND-DONOR-COMPATIBILITY-2026-12-09.md).

No flashing, partition formatting, bootloader or recovery modification, or release publication is enabled.


## Evidence-audit boundary correction — 9 December 2026

The immutable upstream device-facts document is audited only for device, boot, filesystem and partition facts. Kernel Kconfig requirements are checked separately against the pinned Samsung source file `arch/arm64/configs/a31_defconfig` at the DXB1 branch head. The source-readiness audit now receives that exact defconfig after checkout and requires `CONFIG_MMC_CRYPTO_LEGACY=y`, `CONFIG_FSCRYPT_SDP=y`, `CONFIG_SDP=y`, `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`, `CONFIG_BLK_INLINE_ENCRYPTION=y`, and `CONFIG_F2FS_FS_ENCRYPTION=y`. This avoids incorrectly requiring kernel configuration strings to appear in prose documentation. Static Kconfig presence still does not prove runtime Trustonic/SDP behavior or data preservation.


## Strict Kconfig parsing — 9 December 2026

The A31 evidence auditor no longer uses substring checks for critical kernel settings. It parses active and disabled assignments by symbol and requires exactly one assignment with the expected enabled value. A duplicate disabled line or conflicting second value now fails closed. Regression tests cover disabled duplicates, conflicting active duplicates and non-y values. See [Engineering run 22](ENGINEERING-RUN-22-STRICT-KCONFIG-AUDIT-2026-12-09.md).
