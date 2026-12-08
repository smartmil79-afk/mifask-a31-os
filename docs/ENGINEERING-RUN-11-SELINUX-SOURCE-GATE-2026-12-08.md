# Engineering run 11 — Samsung SELinux enforcement source audit

Date: 2026-12-08

## Work completed

Added a read-only auditor for the Samsung A31 kernel's SELinux production-enforcement Makefile gate:

- `tools/audit_selinux_enforcement_makefile.py`
- `tests/test_selinux_enforcement_makefile.py`

The auditor requires exactly one `CONFIG_ALWAYS_ENFORCE=true` compiler definition and verifies that it is nested under all four conditions observed in the pinned Samsung source:

1. `SEC_BUILD_OPTION_VTS == false`
2. `TARGET_BUILD_VARIANT == user`
3. `SEC_BUILD_OPTION_PRODUCT_SHIP == true`
4. `SEC_BUILD_OPTION_SELINUX_ENFORCE == true`

The tests cover the valid guard, missing guard, wrong build variant, missing definition and duplicate definition.

CI now fetches the exact kernel commit in `upstream-sources.yml`, audits `security/selinux/Makefile`, checks the corresponding Kconfig declaration, and runs the new regression tests.

## Source evidence

Kernel repository: https://github.com/Mouhamad10/SM-A315F

Branch: `A315FXXS5DXB1`

Pinned commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`

Inspected files:

- https://github.com/Mouhamad10/SM-A315F/blob/7094c6dc05cfe30576d0f01bf0109bcc1c369ed5/security/selinux/Makefile
- https://github.com/Mouhamad10/SM-A315F/blob/7094c6dc05cfe30576d0f01bf0109bcc1c369ed5/security/selinux/Kconfig

The Makefile only adds `-DCONFIG_ALWAYS_ENFORCE=true` when all four production conditions are met. The Kconfig option depends on SELinux development support and documents that it prevents transition to permissive mode.

This is a source-level guard check only. It does not prove that an Android build actually supplies those variable values, that the resulting object contains the define, that the correct kernel image is packaged, or that runtime SELinux is enforcing. Runtime proof still requires a booted exact SM-A315F and inspection of the live SELinux state.

## Upstream review snapshot

- MIFASK has no open issues or pull requests at the time of this run.
- The stock A31 kernel branch head remains `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- UN1CA `sixteen` remains at `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; no verified `target/a31` exists in the reviewed tree.
- MT6768 kit `main` remains at `7de4b276072cc44261bd154a9daf788084013523`. Its latest commit is A41-specific; the A31 evidence must not be inferred from that delta.
- Upstream draft PR #13 documents a serious Lumi system/vendor variant mismatch: the EROFS release is labelled A315F while vendor_dlkm and odm_dlkm fingerprints identify A315G. Its own notes leave SDK/VNDK, ELF, runtime and physical boot compatibility unresolved. Do not adopt its cross-variant vendor components.

## Validation boundary

The new CI step is triggered by the project validation workflow. Its result must be checked after this commit. No result is claimed here before GitHub Actions completes.

No kernel or ROM was built. No stock AP image was inspected in this run. No proprietary firmware was committed. No flashing, recovery modification, bootloader change, partition formatting or release publication was performed.

## Remaining blockers

1. Complete Android 16 / One UI A31 device target and reviewed build manifest.
2. Lawfully obtained exact SM-A315F stock AP firmware for read-only boot, DTB/DTBO, vbmeta, super/partition and Vendor inspection.
3. Proprietary dependency inventory with matching device/firmware provenance and license review.
4. Reproducible clean stock 4.14.186 build recipe and verified toolchain digest.
5. Exact-device runtime tests for SELinux enforcement, SDP, encryption, radio and hardware.

ROM build eligibility remains CLOSED.
