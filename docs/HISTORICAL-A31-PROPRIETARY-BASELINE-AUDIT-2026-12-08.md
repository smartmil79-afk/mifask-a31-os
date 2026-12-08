# Historical A31 proprietary extraction baseline audit — 2026-12-08

## Decision

The historical LineageOS A31 device tree is useful as an Apache-2.0-licensed structural reference, but its proprietary blob list is **not a verified match** for the MIFASK SM-A315F stock baseline A315FXXS5DXB1. Do not extract, copy, or build against these blobs as if they came from DXB1.

## Immutable source reviewed

- Repository: https://github.com/Galaxy-MT6768/android_device_samsung_a31
- Branch: `thirteen`
- Commit: `d6b9aefcc5799a78c5f25704663eb48fbb80411a`
- Commit subject: `a31: proprietary-files: include tee (#1)`
- Branch commit date: 2023-08-01
- `BoardConfig.mk` blob: `ef1be73b4117983ddfc5626916cdddc1fc2fc922`
- `AndroidProducts.mk` blob: `df79b07cdc6c43416e8c9ee317a7e3c84572fea5`
- `lineage_a31.mk` blob: `631d8214c19e030f5c32c5de798c94070fde17de`
- `proprietary-files.txt` blob: `5113d6a0b1e301ab69c02e7514c15ecea3004a43`

## Direct findings

1. The three product/board makefiles carry SPDX identifier `Apache-2.0`.
2. `BoardConfig.mk` selects `a31_defconfig`, includes the MT6768 common BoardConfig, and unconditionally includes `vendor/samsung/a31/BoardConfigVendor.mk`. That vendor makefile is a required external dependency, not supplied by the device-tree repository.
3. `AndroidProducts.mk` registers `lineage_a31` with user, userdebug and eng lunch choices. This is LineageOS product registration, not a One UI / UN1CA target.
4. The first line of `proprietary-files.txt` states: `Unpinned blobs from a31xx-user 12 SP1A.210812.016 A315FXXU1DVG8 release-keys`.
5. MIFASK's recorded device baseline is `A315FXXS5DXB1`. The blob-list source build is therefore different from the MIFASK baseline. No equality of vendor blobs, TEE components, modem interfaces, firmware partitions, or security patch level can be inferred from the shared SM-A315F model name.
6. The proprietary file list is an extraction manifest; it does not provide redistribution permission for the referenced Samsung binaries. Do not commit extracted blobs or treat the manifest itself as proof that the binaries are licensed for redistribution.

## Required next evidence

- Obtain the exact lawful SM-A315F DXB1 firmware package for the device's CSC and record local SHA-256 values for AP, BL, CP and CSC archives.
- Extract images only in a private workspace. Record partition image hashes, build fingerprints, fstab, VINTF, boot header/ramdisk metadata, DTB/DTBO inventory, AVB descriptors, dynamic-partition metadata and relevant vendor/odm module fingerprints.
- Compare the historical extraction list against the exact DXB1 images and determine every source path, destination path, ELF ABI/SONAME/DT_NEEDED and license/redistribution status.
- Re-extract matching proprietary files locally using a reviewed extractor. Keep all proprietary binaries and private firmware archives out of the public repository.
- Reconcile Samsung TEE/SDP, keydata/keyrefuge, inline encryption and fscrypt dependencies before any vendor or kernel replacement.

## Build decision

No kernel or ROM build is authorized by this audit. The historical tree is an Android 13 LineageOS reference only. A full Android 16 target still requires a maintained, device-specific integration, exact matching proprietary dependencies, a reproducible build recipe and physical SM-A315F validation.

## Safety

This audit is read-only. No firmware was downloaded, no proprietary binary was committed, and no device operation was performed.
