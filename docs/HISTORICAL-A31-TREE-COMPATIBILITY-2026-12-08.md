# Historical A31 device-tree compatibility assessment — 8 December 2026

## Source inspected

Repository: https://github.com/Galaxy-MT6768/android_device_samsung_a31
Branch: `thirteen` (the source URLs returned by GitHub identify this branch)
Files fetched directly from GitHub:

| File | Blob |
|---|---|
| `AndroidProducts.mk` | `df79b07cdc6c43416e8c9ee317a7e3c84572fea5` |
| `BoardConfig.mk` | `ef1be73b4117983ddfc5626916cdddc1fc2fc922` |
| `device.mk` | `9ba7684b8a10f03974e086119b8fae10049fa24c` |
| `lineage_a31.mk` | `631d8214c19e030f5c32c5de798c94070fde17de` |

## Confirmed historical integration facts

- Product name is `lineage_a31`; device codename is `a31`.
- `BoardConfig.mk` sets `TARGET_OTA_ASSERT_DEVICE := a31` and `TARGET_KERNEL_CONFIG := a31_defconfig`.
- It inherits `device/samsung/mt6768-common/BoardConfigCommon.mk`.
- Product/device makefiles inherit `device/samsung/mt6768-common/mt6768.mk`.
- The device makefile declares shipping API level 29.
- The board and product makefiles include proprietary inputs under `vendor/samsung/a31`.
- Product makefile inherits LineageOS common phone configuration and creates a LineageOS product.

These facts confirm a real historical A31 Android device integration, not a generic MT6768 template.

## Compatibility boundary

This is a historical Android 13 / LineageOS-era reference. It does not establish compatibility with Android 16, One UI 8, the current UN1CA build system, or the A315FXXS5DXB1 Android 12 vendor. In particular:

1. Its proprietary vendor makefiles and referenced blobs are external dependencies; their contents, provenance, completeness and redistribution rights were not inspected here.
2. Its common MT6768 inheritance must be reviewed at matching immutable revisions before reuse.
3. Shipping API level 29 is historical configuration, not a value to copy into an Android 16 target.
4. Its product inheritance is LineageOS-specific and cannot be assumed to satisfy UN1CA's target contract.
5. It does not prove boot image v2 packaging, DTB table placement, DTBO compatibility, AVB chain, LP metadata, F2FS inline encryption or Samsung SDP runtime behavior for the intended port.

## Decision

Use this source only as a structural reference for identifying A31-specific interfaces and historical build assumptions. Do not copy it wholesale, do not treat it as an Android 16 target, and do not enable a build from it. Any adaptation must be independently authored or license-reviewed, pinned to immutable common/kernel revisions, and validated against the exact stock firmware and target build system.

No proprietary files were downloaded or committed. No device operations were performed.
