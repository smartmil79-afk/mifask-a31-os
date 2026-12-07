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
