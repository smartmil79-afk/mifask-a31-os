# MIFASK A31 OS

Android 16 / One UI 8 research and compatibility project for Samsung Galaxy A31 (SM-A315F).

> Status: research/build-infrastructure scaffold only. This repository does not contain a ROM, kernel image, recovery image, firmware, or instructions to flash a device.

## Target profile
- Device: Samsung Galaxy A31, SM-A315F
- SoC: MediaTek MT6768 / Helio P65
- RAM/storage: 4 GB / 128 GB
- Current software: One UI 4.1, Android 12
- Reported baseband/build: A315FXXS5DXB1
- Reported kernel: 4.14.186-25681560
- Active CSC: ECT (OJM multi-CSC)
- Target: Android 16 / One UI 8
- Goal: stable daily-use experience

## Upstream research and audit

- [Android 16 upstream research and integration plan](docs/UPSTREAM-RESEARCH.md)
- [Verified upstream audit — 7 December 2026](docs/UPSTREAM-AUDIT-2026-12-07.md)

A device-specific A31 One UI 8 development lead has been identified. The upstream kit includes kernel-porting and diagnostic tools, but it is not a complete ROM builder. Its own guide says the principal Actions workflows are manually triggered, and a GSI packaging success does not prove that Android boots on the phone.

## Engineering constraints
Android 12 vendor compatibility, F2FS, inline encryption, Samsung SDP, device-tree compatibility and hardware-specific drivers are critical. A successful source build is not evidence of a successful physical-device boot.

## Layout
- `device/device-profile.yml`: device facts and evidence status.
- `docs/UPSTREAM-RESEARCH.md`: upstream research and integration plan.
- `docs/UPSTREAM-AUDIT-2026-12-07.md`: verified upstream repository and workflow audit.
- `docs/compatibility-gates.md`: validation and release gates.
- `.github/workflows/profile-validation.yml`: safe metadata validation.

## Release policy
Do not label any artifact a flashable ROM until it is validated on the exact SM-A315F and provenance, hashes and hardware test evidence are recorded. A kernel-only package is not a complete ROM.
