# Historical A31 Android tree structural audit — 2026-12-08

## Scope and evidence

Read-only inspection of the public `Galaxy-MT6768/android_device_samsung_a31` repository, default branch `thirteen`. Retrieved the following files through GitHub:

- `BoardConfig.mk` (blob `ef1be73b4117983ddfc5626916cdddc1fc2fc922`)
- `AndroidProducts.mk` (blob `df79b07cdc6c43416e8c9ee317a7e3c84572fea5`)
- `lineage_a31.mk` (blob `631d8214c19e030f5c32c5de798c94070fde17de`)

This is a historical LineageOS 20/Android 13-era device tree, not an Android 16 One UI target.

## Structural facts

`BoardConfig.mk`:
- Sets `DEVICE_PATH := device/samsung/a31`.
- Optionally inherits `device/samsung/mt6768-common/BoardConfigCommon.mk`.
- Sets OTA assert device to `a31`.
- Selects `a31_defconfig`.
- Unconditionally includes `vendor/samsung/a31/BoardConfigVendor.mk`.

`AndroidProducts.mk` declares `lineage_a31` lunch choices for user, userdebug and eng.

`lineage_a31.mk` inherits AOSP 64-bit and telephony product definitions, the device makefile and LineageOS common product configuration. It sets product identity to Samsung Galaxy A31.

## Integration implications

1. The tree is not self-contained. A build requires the matching MT6768 common tree and a generated/provisioned proprietary vendor tree containing `vendor/samsung/a31/BoardConfigVendor.mk`. The vendor include is mandatory in the inspected file; it is not guarded with `-include`.
2. The product inherits LineageOS-specific makefiles and product variables. It cannot be transplanted into UN1CA/One UI 8 by renaming product variables.
3. `a31_defconfig` is a kernel configuration selector, not proof that the matching kernel source, compiler, dtb packaging or boot image layout is integrated.
4. The inspected `AndroidProducts.mk` and product makefile do not establish dynamic partition metadata, boot header version, DTBO contents, AVB chain, fstab encryption behavior, modem mapping or Samsung SDP runtime behavior.
5. A missing `lineage.dependencies` at the repository root was not found through the contents endpoint. This is not proof that no dependencies exist elsewhere; a complete recursive tree inventory remains required.

## Important correction to source discovery

The Galaxy-MT6768 organization README points to a roomservice manifest using repository `android_device_samsung_a31x` at revision `android-12`, while the inspected repository is named `android_device_samsung_a31` and defaults to `thirteen`. These are distinct repository/ref identifiers. Do not silently substitute one for the other or claim the historical tree is pinned reproducibly until the exact manifest target and commit are verified.

The organization describes Galaxy A31 as actively maintained, but that statement is about its community device work; it does not establish Android 16 / One UI compatibility.

## MIFASK action

No historical device-tree makefiles were copied into MIFASK. The source is Apache-2.0, but its LineageOS build dependencies and proprietary vendor files have separate provenance and compatibility requirements. Reuse remains deferred until a complete dependency and license inventory exists.

## Remaining independent work

- Resolve the exact Android 12/13 device-tree repository and manifest identity.
- Retrieve and audit the common MT6768 tree at a fixed commit.
- Enumerate the complete device tree recursively, including fstab, init, sepolicy, overlays, dependencies and proprietary extraction lists.
- Obtain authorized stock AP firmware and verify its hash locally before parsing boot, DTB, DTBO, vbmeta and partition metadata.
- Keep the full ROM build gated until the One UI target, dependencies, firmware mapping, licensing and reproducible recipe are proven.

## Result

This audit establishes the historical Android tree's actual product structure and mandatory vendor dependency. It does not establish a buildable Android 16 target, a successful kernel build, a complete ROM, or a physical boot. No firmware, proprietary blobs, device writes or release artifacts were created.
