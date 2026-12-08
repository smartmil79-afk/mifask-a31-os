# Historical A31 Android device-tree reference audit — 8 December 2026

## Finding

A separate public Samsung MT6768 community repository contains an actual Galaxy A31 Android device tree:

- Repository: https://github.com/Galaxy-MT6768/android_device_samsung_a31
- Inspected branch resolved by GitHub file URLs: `thirteen`
- This is a historical Android 13 / LineageOS device tree, not an Android 16 / One UI 8 target.

The following files were read from that branch:

| File | Evidence |
|---|---|
| `AndroidProducts.mk` | Defines `lineage_a31-user`, `userdebug`, and `eng` lunch choices. |
| `BoardConfig.mk` | Sets `DEVICE_PATH := device/samsung/a31`, includes `device/samsung/mt6768-common/BoardConfigCommon.mk`, asserts OTA device `a31`, and selects `a31_defconfig`. |
| `device.mk` | Inherits `device/samsung/mt6768-common/mt6768.mk`, includes an A31 resource overlay, and inherits `vendor/samsung/a31` proprietary makefiles. |
| `lineage_a31.mk` | Defines product `lineage_a31`, device `a31`, Samsung manufacturer/brand, and Galaxy A31 model. |

The inspected device-tree files declare SPDX `Apache-2.0` and retain 2022 LineageOS copyright notices.

## Engineering significance

This is an independently useful A31-specific Android build reference. It provides concrete historical product/board integration, a common MT6768 inheritance boundary, the expected A31 kernel defconfig name, and the proprietary vendor makefile interface. This is materially more useful than a generic MT6768 device tree.

It does **not** prove Android 16 compatibility. The tree is on a historical Android 13 branch, declares `PRODUCT_SHIPPING_API_LEVEL := 29`, depends on a separate MT6768 common tree and proprietary vendor tree, and uses LineageOS product inheritance rather than UN1CA's Samsung One UI build system.

## Reuse decision

- Use as a read-only reference for A31 product identity, build-system conventions and historical device-specific integration.
- Do not copy the tree wholesale into MIFASK or claim it is a One UI 8 target.
- Before adapting any file, inspect the exact common-tree revision, vendor tree provenance, file-level SPDX/copyright notices, init/fstab, sepolicy, VINTF, kernel/DTB expectations and proprietary extraction recipe.
- Keep the stock SM-A315F 4.14.186 source and Android 12 Vendor ABI as separate compatibility constraints.
- Any Android 16 adapter must explicitly reconcile the old Android 13 product interfaces with the chosen Android 16 build system and the exact A315F firmware baseline.

## Licensing boundary

The inspected A31 device-tree files carry SPDX Apache-2.0 identifiers. That does not automatically license the separate common tree, vendor blobs, firmware, overlays or every referenced dependency. Perform a per-repository and per-file license audit before importing code or distributing outputs.

## Status

- Historical A31 Android device tree: **located and inspected**.
- Android 16 suitability: **not established**.
- One UI 8 / UN1CA adapter: **not established**.
- Common/vendor dependency revisions: **not yet pinned and audited**.
- ROM build gate: **remains closed**.
