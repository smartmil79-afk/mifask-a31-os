# MIFASK A31 OS

Android 16 / One UI 8 research and device-integration project for Samsung Galaxy A31 (SM-A315F).

> Status: early integration stage. No MIFASK ROM, boot image, recovery image or firmware artifact has been built or device-tested. Do not flash project outputs.

## Target profile
- Device: Samsung Galaxy A31, SM-A315F
- SoC: MediaTek MT6768 / Helio P65
- RAM/storage: 4 GB / 128 GB
- Current software: One UI 4.1, Android 12
- Reported baseband/build: A315FXXS5DXB1
- Target: Android 16 / One UI 8
- Goal: stable daily-use experience

## Current development status

The A31-specific porting kit is more than a generic MT6768 reference: its maintainer describes historical One UI 8 / Android 16 bring-up on the stock A315FXXS5DXB1 vendor. Its current GSI Port Engine remains a separate system-image-only workflow and does not produce a complete ROM. The reviewed UN1CA `sixteen` branch still has no expected `target/a31` directory and its public supported-device list does not list SM-A315F. MIFASK has not yet independently reproduced the upstream One UI 8 bring-up or verified a complete, immutable and license-reviewed end-to-end build recipe. See the updated ROM integration readiness report for the distinction and exact prerequisites.

- [ROM integration readiness and blocker report](docs/ROM-INTEGRATION-READINESS.md)
- [Engineering run 24 — Linux 6.6 preflight and hardware gaps — 9 December 2026](docs/ENGINEERING-RUN-24-LINUX66-PREFLIGHT-AND-HARDWARE-GAPS-2026-12-09.md)
- [Engineering run 25 — stock kernel workflow reproducibility audit — 9 December 2026](docs/ENGINEERING-RUN-25-STOCK-KERNEL-WORKFLOW-AUDIT-2026-12-09.md)
- [Engineering run 11 — strict upstream revision validation — 8 December 2026](docs/ENGINEERING-RUN-11-STRICT-REVISION-VALIDATION-2026-12-08.md)
- [Engineering run 11 — source readiness and cross-variant evidence](docs/ENGINEERING-RUN-11-2026-12-08.md)
- [Engineering run 12 — upstream pin provenance and CI drift audit](docs/ENGINEERING-RUN-12-2026-12-08.md)
- [Engineering run 11 — stock kernel source-pin coverage — 8 December 2026](docs/ENGINEERING-RUN-11-KERNEL-PIN-AUDIT-2026-12-08.md)
- [Engineering run 11 — pinned Samsung SELinux enforcement source audit](docs/ENGINEERING-RUN-11-SELINUX-SOURCE-GATE-2026-12-08.md)
- [Android 16 upstream research](docs/UPSTREAM-RESEARCH.md)
- [Verified upstream audit — 7 December 2026](docs/UPSTREAM-AUDIT-2026-12-07.md)
- [A31 kernel device-tree and boot-chain source audit — 8 December 2026](docs/A31-KERNEL-DTS-AUDIT-2026-12-08.md)
- [Upstream A31 kernel build failure triage — 8 December 2026](docs/A31-KERNEL-BUILD-FAILURE-TRIAGE-2026-12-08.md)
- [A31 kernel workflow reproducibility and patch-safety audit — 8 December 2026](docs/A31-KERNEL-WORKFLOW-REPRODUCIBILITY-AUDIT-2026-12-08.md)
- [Upstream A31 kernel build-pipeline audit — 7 December 2026](docs/UPSTREAM-BUILD-PIPELINE-AUDIT-2026-12-07.md)
- [A31 upstream source licensing and reuse audit — 8 December 2026](docs/A31-SOURCE-LICENSING-AUDIT-2026-12-08.md)
- [Historical A31 Android device-tree reference audit — 8 December 2026](docs/HISTORICAL-A31-DEVICE-TREE-REFERENCE-AUDIT-2026-12-08.md)
- [Historical A31 tree compatibility assessment — 8 December 2026](docs/HISTORICAL-A31-TREE-COMPATIBILITY-2026-12-08.md)
- [Historical Android tree structural audit — 8 December 2026](docs/A31-HISTORICAL-ANDROID-TREE-STRUCTURAL-AUDIT-2026-12-08.md)
- [Additional A31 kernel candidate review — 8 December 2026](docs/ADDITIONAL-A31-KERNEL-CANDIDATE-REVIEW-2026-12-08.md)
- [Stock A31 defconfig SELinux security finding — 8 December 2026](docs/A31-STOCK-DEFCONFIG-SELINUX-FINDING-2026-12-08.md)
- [SELinux development-mode and production-enforcement audit — 8 December 2026](docs/A31-SELINUX-DEVELOP-ENFORCEMENT-AUDIT-2026-12-08.md)
- [Engineering run 14 — inline encryption and F2FS encryption audit coverage — 8 December 2026](docs/ENGINEERING-RUN-14-2026-12-08.md)
- [Engineering run 15 — verified source and CI snapshot — 8 December 2026](docs/ENGINEERING-RUN-15-2026-12-08.md)
- [Upstream A31 kit safety and provenance audit — 8 December 2026](docs/UPSTREAM-A31-KIT-SAFETY-AND-PROVENANCE-AUDIT-2026-12-08.md)
- [Historical A31 proprietary extraction baseline audit — 8 December 2026](docs/HISTORICAL-A31-PROPRIETARY-BASELINE-AUDIT-2026-12-08.md)
- [Compatibility and release gates](docs/compatibility-gates.md)

## Repository layout
- device/device-profile.yml: device facts and evidence status.
- upstream-sources.yml: pinned source references and integration status.
- docs/: research, audits, compatibility gates and integration decisions.
- .github/workflows/profile-validation.yml: metadata and target-contract validation.
- tools/validate_a31_contract.py: fail-closed consistency checks for firmware, partition, encryption and release claims.
- tools/audit_upstream_readiness.py: compares observed upstream heads with immutable reviewed pins; drift is reported, never auto-adopted.
- .github/workflows/rom-source-readiness.yml: inspects upstream source heads and historical A31 tree; reports missing target as BLOCKED without misclassifying the evidence job as a CI failure.

## Safety and release policy

Do not label any artifact a flashable ROM until it is built from a reviewed device-specific source configuration, its provenance and hashes are recorded, and it is validated on the exact SM-A315F. Preserve the stock recovery path and encrypted user data. No automated flashing, partition formatting or release publication is enabled. A kernel-only package or GSI packaging job is not a complete ROM.


## Latest engineering report

- [Engineering run 37 — provenance CI confirmed and source-readiness reconciliation — 9 December 2026](docs/ENGINEERING-RUN-37-PROVENANCE-CI-CONFIRMATION-2026-12-09.md)


- [Engineering run 36 — immutable upstream A31 device-facts provenance gate — 9 December 2026](docs/ENGINEERING-RUN-36-IMMUTABLE-UPSTREAM-DEVICE-FACTS-PROVENANCE-2026-12-09.md)

- [Engineering run 35 — upstream One UI 8 bring-up and boot-chain evidence reconciliation — 9 December 2026](docs/ENGINEERING-RUN-35-UPSTREAM-BRINGUP-AND-BOOT-CHAIN-RECONCILIATION-2026-12-09.md)

- [Engineering run 33 — upstream A31 S2MU106 DTBO preflight failure analysis — 9 December 2026](docs/ENGINEERING-RUN-33-UPSTREAM-DTBO-PREFLIGHT-FAILURE-2026-12-09.md)


- [Engineering run 32 — exact stock SELinux configuration and production build-gate reconciliation — 9 December 2026](docs/ENGINEERING-RUN-32-EXACT-STOCK-SELINUX-CONFIG-RECONCILIATION-2026-12-09.md)

- [Engineering run 30 — fail-closed duplicate Kconfig assignments — 9 December 2026](docs/ENGINEERING-RUN-30-KCONFIG-DUPLICATE-ASSIGNMENT-GATE-2026-12-09.md)

- [Engineering run 29 — stock SELinux defconfig release blocker — 9 December 2026](docs/ENGINEERING-RUN-29-STOCK-SELINUX-DEFCONFIG-BLOCKER-2026-12-09.md)

- [Engineering run 27 — vendor provenance and cross-variant compatibility gate — 9 December 2026](docs/ENGINEERING-RUN-27-VENDOR-PROVENANCE-AND-COMPATIBILITY-GATE-2026-12-09.md)

- [Engineering run 26 — YAML CI failure triage and repair — 9 December 2026](docs/ENGINEERING-RUN-26-YAML-CI-FAILURE-REPAIR-2026-12-09.md)


- [Engineering run 24 — upstream work-item and license reconciliation — 9 December 2026](docs/ENGINEERING-RUN-24-UPSTREAM-WORK-ITEM-AND-LICENSE-RECONCILIATION-2026-12-09.md)

- [Engineering run 23 — upstream head reconciliation and build gates — 9 December 2026](docs/ENGINEERING-RUN-23-UPSTREAM-HEAD-RECONCILIATION-2026-12-09.md)

- [Upstream A31 kit safety and licensing boundary audit — 9 December 2026](docs/UPSTREAM-A31-KIT-SAFETY-AND-LICENSING-BOUNDARY-2026-12-09.md)

- [Engineering run 22 — strict stock Kconfig audit — 9 December 2026](docs/ENGINEERING-RUN-22-STRICT-KCONFIG-AUDIT-2026-12-09.md)
- [Engineering run 19 — immutable A31 Android 16 evidence audit — 9 December 2026](docs/ENGINEERING-RUN-19-IMMUTABLE-A31-ANDROID16-EVIDENCE-2026-12-09.md)

- [Engineering run 18 — SDP and boot-chain evidence reconciliation — 9 December 2026](docs/ENGINEERING-RUN-18-SDP-AND-BOOT-CHAIN-EVIDENCE-2026-12-09.md)

- [Engineering run 16 — firmware provenance and CI evidence reconciliation — 9 December 2026](docs/ENGINEERING-RUN-16-FIRMWARE-PROVENANCE-RECONCILIATION-2026-12-09.md)
- [Source-readiness recovery and upstream evidence (2026-12-08)](docs/ENGINEERING-RUN-14-SOURCE-READINESS-RECOVERY-2026-12-08.md)

- [Engineering run 28 — upstream head refresh and build blockers — 9 December 2026](docs/ENGINEERING-RUN-28-UPSTREAM-HEAD-REFRESH-2026-12-09.md)

- [Engineering run 31 — corrected upstream diff and stock kernel workflow audit — 9 December 2026](docs/ENGINEERING-RUN-31-UPSTREAM-DIFF-AND-KERNEL-WORKFLOW-AUDIT-2026-12-09.md)


- [Engineering run 34 — firmware-baseline contract repair — 9 December 2026](docs/ENGINEERING-RUN-34-FIRMWARE-BASELINE-CONTRACT-REPAIR-2026-12-09.md)
