# Android 16 / One UI 8 upstream research

Research date: 2026-12-07

## Confirmed target identity

- Device: Samsung Galaxy A31, SM-A315F (user-provided screenshot)
- Active CSC: ECT
- Multi-CSC family: OJM
- Android / One UI: Android 12 / One UI 4.1
- Build and baseband: A315FXXS5DXB1
- Kernel: 4.14.186-25681560
- SELinux: Enforcing
- SoC: MediaTek MT6768 / Helio P65
- RAM and storage: 4 GB / 128 GB (user-reported)

## Upstream lead

A public project, [Mouhamad10/mt6768-a31-porting-kit](https://github.com/Mouhamad10/mt6768-a31-porting-kit), describes work targeting the exact SM-A315F on an Android 16 / One UI 8 port while retaining the Android 12 stock vendor build A315FXXS5DXB1.

Its README identifies these related source trees:
- A31 One UI 8 ROM work: Mouhamad10/UN1CA, branch `sixteen`
- A31 stock 4.14.186 kernel: Mouhamad10/SM-A315F, branch `A315FXXS5DXB1`
- A31 kernel porting documentation and patches: this porting-kit repository

The kit's getting-started guide describes separate manual GitHub Actions for boot-log triage, GSI packaging, and kernel packaging. These workflows are not a complete ROM build pipeline. A generated artifact or successful CI job is not proof of a successful physical-device boot.

## Compatibility risks documented by upstream

The upstream device-facts document identifies the following as critical and requiring independent verification against the exact device images:
- Android boot image v2 and device-tree table / DTBO compatibility
- F2FS user data, inline encryption, fscrypt and Samsung SDP key partitions
- Stock Android 12 vendor and 4.14 kernel-module ABI compatibility
- MediaTek modem, Wi-Fi, Bluetooth, GPS, camera, display, touch, thermal and power drivers

These are upstream project claims, not yet independently validated by MIFASK. Do not use unverified partition images or treat a generic GSI/kernel package as MIFASK A31 OS.

## MIFASK integration plan

1. Pin and review upstream source commits, licenses, build requirements and target-device declarations.
2. Confirm ECT/OJM firmware identity and obtain a lawful, exact stock firmware baseline; record hashes and partition metadata without committing proprietary images.
3. Compare the upstream device tree, kernel configuration, vendor interfaces and build recipes against the A315FXXS5DXB1 baseline.
4. Create a reproducible Android 16 build integration for the exact SM-A315F target.
5. Run static checks and build validation; record toolchain, source revisions, logs and SHA-256 hashes.
6. Keep release artifacts disabled until independent hardware validation confirms boot, encrypted data, telephony, Wi-Fi, Bluetooth, GPS, cameras, fingerprint, audio, sensors, charging, suspend/resume and thermal stability.

## Current status

- Target identity and active CSC: confirmed from user screenshot.
- Upstream Android 16 / One UI 8 A31 development lead: identified; upstream claims require review.
- MIFASK Android 16 ROM build: not yet implemented.
- MIFASK flashable package: not enabled.
- Physical-device Android 16 boot: not tested.
- Daily-driver release: not approved.
