# Firmware and partition audit — SM-A315F

## Status

**Phase:** firmware and partition reconnaissance  
**Result:** source-level map captured; exact-device verification remains blocked  
**Reference source:** `Mouhamad10/mt6768-a31-porting-kit`  
**Pinned source commit:** `a888e4d0aea9d54e93e79c9132f1461596914f3c`  
**Reviewed files:** `docs/01-device-facts.md`, `flashable/README.md`, `flashable/META-INF/com/google/android/update-binary`, `tools/patch_vendor_fstab.sh`

This document is an engineering inventory, not an installation guide. The reference kit's findings are not proof that the user's installed firmware has the same layout.

## Candidate device and firmware baseline

| Item | Reference-kit value | MIFASK evidence status |
|---|---|---|
| Device | Samsung SM-A315F, codename `a31` | Target identity recorded; physical identity not independently checked |
| SoC | MediaTek MT6768 / Helio P65 | Source-documented |
| Baseline firmware | `A315FXXS5DXB1`, Android 12 | Reported by source; exact image not acquired or hashed |
| Boot image | Android boot header v2, 2048-byte page | Source-documented; exact image not parsed |
| DTB | Android DT table inside boot image | Source-documented; exact image not parsed |
| DTBO | Separate `dtbo` partition | Source-documented; exact image not parsed |
| Vendor | Android 12, ext4 | Source-documented; exact image not inspected |

## Candidate partition inventory

The reference kit lists these names under `/dev/block/by-name/`:

- Boot chain / recovery: `boot`, `recovery`, `dtbo`, `vbmeta`, `vbmeta_samsung`, `lk`
- Logical/system storage: `super` (contains system/vendor/product/odm according to the source)
- User and metadata: `userdata`, `metadata`, `misc`, `param`, `up_param`
- Modem / radio: `md1img`, `md_udc`, `nvdata`, `nvcfg`, `efs`, `protect1`, `protect2`
- Trusted execution / platform firmware: `tee1`, `gz1`, `gz2`, `spmfw`, `scp1`, `sspm_1`, `uh`
- Device state / calibration: `persist`, `proinfo`, `efuse`
- Samsung data / regional content: `keydata`, `keyrefuge`, `prism`, `optics`, `omr`, `carrier`

**Important:** this is a name inventory only. No byte offsets, partition sizes, GUIDs, block-device paths, logical-partition metadata, slot scheme, or exact installed-device values have been verified by MIFASK. Do not use this list to construct a partition writer or installer.

The source identifies modem NV data in `nvdata`, `protect_f`, `protect_s`, and `efs`, including IMEI-related data. These areas are explicitly outside the scope of any MIFASK kernel/ROM packaging work.

## Boot and data compatibility findings

The reference source describes:
- `/data` as F2FS with inline crypto and AES-256 file encryption.
- Samsung SDP dependencies involving `/keydata` and `/keyrefuge`.
- Kernel support requirements including inline crypto, fscrypt, and Samsung SDP.
- A boot-image DTB plus a separate `dtbo` partition.

These are critical compatibility requirements, not optional optimizations. MIFASK has not independently tested them against the exact installed firmware or a device.

## Installer audit — reference kit is not reusable as-is

The reference kit's TWRP package is a narrowly scoped vendor-fstab patch for a particular GSI/vendor boot issue. It:
- remounts `/vendor` read-write;
- scans vendor fstab files;
- comments out matching `product /product` entries by overwriting a byte in-place.

The companion image tool copies and modifies a vendor image and changes filesystem allocation/metadata while preparing the patch. Neither tool is a generic A31 firmware extractor or a general ROM installer.

**MIFASK decision:** do not copy, invoke, adapt, or package these scripts as a general-purpose installer. Their target assumptions are specific to the source kit's tested vendor/GSI combination. No MIFASK code will write to `vendor`, `boot`, `recovery`, `dtbo`, `vbmeta`, modem/NV, calibration, or encryption-key partitions during this phase.

## Evidence still required before partition-map promotion

1. Exact model and regional/CSC identity for the target handset.
2. Exact stock firmware package corresponding to the installed build, with provenance and SHA-256 hashes recorded outside the public source repository.
3. Read-only inspection of the firmware package's partition manifest and image metadata.
4. Verification of boot, recovery, dtbo, vbmeta, super/logical-partition and userdata metadata.
5. Confirmation of slot strategy, AVB/vbmeta chain, partition sizes and block-device names.
6. Comparison of firmware build/fingerprint, vendor fingerprint, security patch and kernel ABI.
7. Independent review of all proposed package assertions and write targets.

## Gate decision

- Candidate partition names: **documented from reference source**.
- Exact installed-device partition map: **not verified**.
- Exact stock firmware acquired and hashed by MIFASK: **no**.
- Installer or partition-write implementation: **not authorized / not implemented**.
- Flashable ZIP, ROM build, or device boot validation: **disabled / not claimed**.

The next engineering step is to inspect an authorized exact stock firmware package as data only, record its hashes and parse its manifest/images without writing anything to a handset.