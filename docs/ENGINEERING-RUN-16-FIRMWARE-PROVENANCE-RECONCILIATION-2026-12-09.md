# Engineering run 16 — firmware provenance and CI evidence reconciliation

Date: 9 December 2026

## Repository and upstream inspection

Inspected the MIFASK default branch, source manifest, device profile, A31 target spec, target contract, both validation workflows, kernel defconfig auditor, and regression tests.

Latest inspected upstream commits:
- UN1CA `sixteen`: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439` (16 October 2026).
- MT6768 porting kit `main`: `7de4b276072cc44261bd154a9daf788084013523` (7 December 2026); latest change is A41-specific.
- Samsung SM-A315F kernel `A315FXXS5DXB1`: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5` (8 October 2026).
- Historical A31 tree `thirteen`: `d6b9aefcc5799a78c5f25704663eb48fbb80411a` (1 August 2023).

The MIFASK repository has no open issues. The MT6768 kit query returned no open issues. The source branches still require deliberate review before any new pin is adopted.

## Important evidence distinction: firmware artifact provenance vs local possession

The target contract records external upstream artifact metadata for the reported DXB1 Vendor and AP package, including artifact identifiers and SHA-256 values. It explicitly says the Vendor image is not in the MIFASK workspace and that local byte re-verification remains pending.

Therefore, the earlier shorthand “stock firmware unavailable” needs precision: external provenance metadata has been recorded, but the actual authorized AP/Vendor bytes have not been retrieved into a controlled local analysis workspace and independently hashed there. Metadata is not equivalent to local image inspection.

The historical Android 13 device tree remains a separate reference. Its proprietary-files header identifies DVG8 blobs, so that list is not a DXB1 extraction manifest.

## Stock kernel configuration facts

The pinned A31 `a31_defconfig` has previously been inspected and records:
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y`
- `CONFIG_F2FS_FS=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`
- `CONFIG_SDP=y`
- `CONFIG_CRYPTO_AES=y`
- `CONFIG_CRYPTO_XTS=y`
- `CONFIG_SECURITY_SELINUX_DEVELOP=y`
- `CONFIG_ALWAYS_PERMISSIVE=y`
- `CONFIG_ALWAYS_ENFORCE` unset

These are source configuration facts only. They do not prove working inline-crypto hardware, Samsung SDP key handling, successful mount/decryption of existing userdata, runtime SELinux enforcement, or a bootable Android 16 kernel. The existing auditor and contract tests remain static checks.

## CI evidence inspected

MIFASK validation run `48169303442` (#129) completed with conclusion `success`. Its single job completed all substantive steps:
1. Device profile and source pins.
2. A31 target contract and firmware evidence boundaries.
3. Defconfig, SELinux and upstream readiness regression suites.
4. Pinned Samsung SELinux source-gate audit.

No artifacts were attached to this validation run. This was metadata/source validation, not a kernel or ROM build.

The source-readiness workflow itself fetches live branch heads and compares them with immutable reviewed pins; it is a provenance observation workflow, not a reproducible build pipeline.

## Blockers and next evidence required

- Retrieve the authorized exact DXB1 AP package and relevant CSC-matched Vendor image into a controlled workspace; independently verify hashes before parsing.
- Inspect boot header v2, DT table/DTBO, vbmeta/AVB, fstab, partition sizes/offsets, logical metadata and installed bootloader identity.
- Reconcile the external Vendor artifact metadata with actual local bytes.
- Complete proprietary dependency and license review, including TEE and SDP-related components.
- Establish a clean stock 4.14.186 kernel build with immutable compiler/toolchain hashes and exact defconfig.
- Implement and review a complete A31 Android 16 target and vendor compatibility design before any ROM build.
- Validate encrypted-data preservation, radio/peripherals, thermal behaviour and recovery on the exact SM-A315F.

## Release and safety status

No kernel or ROM compilation is claimed. No ROM artifact or physical Android 16 boot exists. Build, flashable-package and publication gates remain closed. No flashing, partition formatting, bootloader change, recovery modification, proprietary firmware commit or user-data handling was performed.
