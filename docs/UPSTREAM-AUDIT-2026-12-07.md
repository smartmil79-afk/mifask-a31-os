# Upstream audit — 2026-12-07

## Scope

Read-only review of the public A31 porting kit and the source repositories it references. This is an engineering audit, not a ROM build or device test.

## Repository verification

- Porting kit: https://github.com/Mouhamad10/mt6768-a31-porting-kit
  - Public repository; default branch `main`.
  - Its repository metadata reports a recent push on 2026-12-07.
- ROM lead: https://github.com/Mouhamad10/UN1CA
  - Public fork; repository metadata identifies GPL-3.0.
  - The kit documents branch `sixteen` as its Android 16 / One UI 8 lead. Branch contents and reproducible build instructions still need direct verification before integration.
- Kernel lead: https://github.com/Mouhamad10/SM-A315F
  - Public fork; repository metadata reports a recent push on 2026-12-05.
  - The kit documents branch `A315FXXS5DXB1` as the stock 4.14.186 kernel source lead. The exact branch and commit must be pinned before use.

## What the porting kit actually provides

The kit contains a substantial kernel-porting and diagnostics toolbox: a 29-patch A31 kernel patch stack, A31 defconfig, kernel build workflow, boot-image and DT tools, boot-log analysis, system-tree inspection, and GSI packaging workflows.

Its own `docs/GETTING-STARTED.md` says its three primary GitHub Actions are manual `workflow_dispatch` workflows. The GSI workflow normalizes and packages a supplied GSI; it does not make the GSI boot. The kernel workflow builds and packages a kernel ZIP; that is not a complete Android 16 ROM.

The upstream `docs/02-kernels-and-sources.md` describes:
- Stock A31 kernel: 4.14.186, Android 12 baseline.
- A 4.19.325 experimental port based on the Xiaomi Redmi 12 MT6768 tree, with 29 A31 patches.
- The documented 4.19 image builds, boots briefly, then crashes in the thermal sysrst cooler. The thermal fix is marked pending.
- The kit also names a 4.14.186 community kernel as its working reference. Its claimed device functionality must be independently tested.

## Critical compatibility requirements recorded upstream

The upstream device-facts document identifies these as high-risk:
- Android boot image v2 and the A31 DT table / DTBO relationship.
- F2FS, inline encryption, fscrypt and Samsung SDP keydata/keyrefuge support.
- Stock Android 12 vendor and 4.14 kernel-module ABI.
- MediaTek modem, Wi-Fi, Bluetooth, GPS, camera, display, touch, thermal and power drivers.

The upstream guide warns that an incompatible kernel can prevent /data from mounting and risks data loss. No MIFASK artifact may be flashed on the basis of static inspection alone.

## MIFASK decision

1. Do not adopt the experimental 4.19 kernel as the first boot candidate while its documented thermal crash remains unresolved.
2. Treat the stock 4.14.186 kernel and Android 12 vendor as the conservative compatibility baseline while investigating the Android 16 userspace port.
3. Verify the ROM branch, build manifest, proprietary-file requirements, licenses, exact source commits and build instructions before attempting a build.
4. Keep proprietary Samsung firmware/vendor files out of the public MIFASK repository. Require exact stock firmware provenance and hashes for local build inputs.
5. Build and test non-flashing validation first. No flashable release until image integrity, partition assumptions, encryption compatibility, and exact-device hardware tests are evidenced.

## Current MIFASK status after this audit

- Upstream repositories identified and repository metadata checked.
- Porting-kit docs and workflow scope reviewed.
- No Android ROM source has been integrated.
- No MIFASK Android 16 build has been run.
- No boot image or flashable ROM has been produced.
- No physical-device test has been performed.


## Follow-up verification — 7 December 2026, 19:25 WAT

A second source-level pass was completed against the exact pinned upstream commits:

- UN1CA `sixteen`: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`.
- A31 porting kit `main`: `a888e4d0aea9d54e93e79c9132f1461596914f3c`.
- A31 kernel `A315FXXS5DXB1`: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.

### Confirmed ROM-target blocker

The complete UN1CA branch tree contains 3,244 entries. Its target directories are for A52/A52s/A53/A71/A72/A73/M52/O1S/P3S/R0Q/R8Q/R9S/T2S families. There is no `target/a31` and no A31/MT6768-specific path in the inspected tree. This confirms that the pinned UN1CA branch is not a ready-to-build SM-A315F target. A generic UN1CA build would not be a valid MIFASK A31 ROM build.

The A31 kit README describes a One UI 8 port on the stock A12 vendor, but that statement is not enough to identify a complete, reproducible ROM target in the pinned UN1CA fork. The discrepancy remains open: a separate target repository/branch or private integration may exist, but it has not been evidenced in the public pinned tree.

### Confirmed kernel configuration evidence

The A31 kit's `configs/a31_defconfig` is explicitly a Linux/arm64 4.14.186 configuration. Static inspection confirms:
- `CONFIG_F2FS_FS=y`
- `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`
- `CONFIG_MMC_CRYPTO_LEGACY=y`
- `CONFIG_SDP=y`
- `CONFIG_FSCRYPT_SDP=y`
- `CONFIG_DM_VERITY_AVB=y`
- `CONFIG_EROFS_FS=y`

These are useful configuration-presence checks for the documented stock-vendor encryption path. They do not prove the kernel source compiles, that runtime crypto works, or that the target can boot Android 16. The kit's own device-facts document identifies `/keydata` and `/keyrefuge` as Samsung SDP partitions and warns that a failed /data crypto path can lead to a mount/format risk.

### Build workflow exclusion

The kit's `.github/workflows/build-kernel.yml` defaults to an SM-A415F repository/ref and an `a41_defconfig`. Its comments explicitly disable applying the A31 patch stack to that A41 source. It builds a kernel Image.gz and creates a flashable kernel ZIP, not a full Android ROM. It is therefore not a valid MIFASK A31 ROM build pipeline and must not be reused as one.

### Actions evidence

MIFASK's `A31 ROM source readiness` workflow successfully cloned the pinned UN1CA and A31 kit commits, found no `target/a31`, uploaded the readiness report artifact, and then failed its deliberate enforcement gate. This is an expected blocker signal, not a broken validation job. The separate project metadata validation workflow passed on the same project head. The report artifact is attached to Actions run 47885102344.

### Revised next engineering gate

Do not start a generic Android build or fabricate `device/a31` files from the 4.14 kernel defconfig. The next required inputs are a verifiable ROM target source (repository + branch/commit + build manifest and device configuration) and an exact, lawful SM-A315F stock firmware set with partition metadata and proprietary dependency extraction provenance. Once those are available, build integration can be implemented and tested without publishing or flashing. Until then, kernel-only work may be evaluated independently but cannot satisfy the Android 16 ROM objective.
