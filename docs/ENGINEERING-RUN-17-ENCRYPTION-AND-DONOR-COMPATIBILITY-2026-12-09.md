# Engineering run 17 — A31 encryption configuration and donor compatibility review

Date: 2026-12-09

## Evidence reviewed

- MIFASK source contract: `upstream-sources.yml` (DXB1 vendor baseline; stock kernel reference 4.14.186).
- Samsung SM-A315F kernel: `Mouhamad10/SM-A315F@7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- Historical A31 device tree: `Galaxy-MT6768/android_device_samsung_a31@d6b9aefcc5799a78c5f25704663eb48fbb80411a`.
- Historical `BoardConfig.mk` blob SHA: `ef1be73b4117983ddfc5626916cdddc1fc2fc922`.
- Historical `proprietary-files.txt` blob SHA: `5113d6a0b1e301ab69c02e7514c15ecea3004a43`.
- Stock kernel `a31_defconfig` blob SHA: `9849f31fc26d57dd1ecb7fd448ad83d182d6a98b`.
- Upstream porting-kit draft PR #13 (Lumi vendor ↔ GSI bridge), reviewed as an open draft.

## Static kernel configuration observations

The pinned stock A31 defconfig contains:

- `CONFIG_F2FS_FS=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`
- `CONFIG_FS_ENCRYPTION=y`
- `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y`
- `CONFIG_KEYS=y`
- `CONFIG_TEE=y`
- `# CONFIG_DM_DEFAULT_KEY is not set`
- `# CONFIG_TEEGRIS_TEE_SUPPORT is not set`

Interpretation: this is useful static evidence for F2FS, fscrypt and inline block-encryption support in the pinned config. It does **not** prove that the running stock firmware uses these exact options, that Samsung SDP keydata/keyrefuge integration works with a replacement userspace, or that existing encrypted userdata remains accessible. Generic `CONFIG_TEE` is not evidence of a particular Samsung TEEgris implementation. The absence of `CONFIG_DM_DEFAULT_KEY` must not be “fixed” by enabling it without matching stock fstab, kernel source, vendor and runtime evidence.

## Device-tree and proprietary baseline observations

The historical board configuration selects `a31_defconfig`, inherits `device/samsung/mt6768-common/BoardConfigCommon.mk`, and includes `vendor/samsung/a31/BoardConfigVendor.mk`. This is a historical Android 13/LineageOS integration reference, not an Android 16 target.

The historical proprietary manifest explicitly identifies blobs from `A315FXXU1DVG8`, not the MIFASK-recorded `A315FXXS5DXB1` baseline. It is not approved as a DXB1 extraction manifest. The blob list remains separately licensed and must not be redistributed.

## Cross-variant donor warning

Open draft PR #13 in the MT6768 porting kit reports that an image labelled SM-A315F has `vendor_dlkm` and `odm_dlkm` fingerprints identifying SM-A315G. The PR itself flags this as a high-risk cross-variant mismatch and remains draft. MIFASK must not use those modules or treat the image label as proof of A315F compatibility. Its reported successful System EROFS build and static audits are not a physical A315F boot result; the PR explicitly leaves runtime and hardware validation unresolved.

## CI evidence inspected

MIFASK validation run `48182806396` (#130) is now confirmed completed with conclusion `success`. Its only job, `validate-project`, completed every listed step successfully: checkout, source/device profile validation, target contract and firmware evidence boundaries, regression tests, and pinned Samsung SELinux source audit. It produced no artifacts. This was metadata/static validation, not a kernel or ROM build.

## Decisions and next work

1. Keep the stock 4.14.186 source/config as a reference baseline; do not claim runtime SDP validation from Kconfig.
2. Do not enable DM default-key, change fstab, or substitute TEE/SDP components without exact stock image and runtime evidence.
3. Reject A315G `vendor_dlkm`/`odm_dlkm` as an A315F donor absent a separate exact-variant provenance and compatibility proof.
4. Obtain the authorized exact SM-A315F DXB1 AP package and CSC evidence; locally verify hashes, then inspect boot, DTB/DTBO, vbmeta, super/partition metadata, fstab, Vendor/ODM and encryption dependencies.
5. Build the complete Android 16 device target only after the exact firmware mapping, dependencies, licenses and reproducible build recipe are reviewed.

No firmware was downloaded or committed in this run. No kernel build, ROM build, device boot, flashing, partition formatting, bootloader/recovery modification or release publication occurred.
