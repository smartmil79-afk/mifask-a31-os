# Engineering run 11 — source readiness and cross-variant evidence

Date: 2026-12-08

## Repository snapshot

- MIFASK main: latest inspected commit `f3639da24ca0ed6190cbb8a17f9ebf17db373c8f`.
- UN1CA `sixteen`: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; no verified `target/a31`.
- MT6768 porting kit `main`: `7de4b276072cc44261bd154a9daf788084013523`; latest reviewed delta is A41-specific.
- Stock SM-A315F kernel `A315FXXS5DXB1`: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- Historical A31 LineageOS device tree `thirteen`: its BoardConfig selects `a31_defconfig`, inherits `mt6768-common`, and unconditionally includes `vendor/samsung/a31/BoardConfigVendor.mk`. It is a historical Android tree, not an Android 16 One UI target.

## New compatibility blocker: cross-variant vendor evidence

Open upstream draft PR #13 in `Mouhamad10/mt6768-a31-porting-kit` describes an EROFS release labelled SM-A315F whose `vendor_dlkm` and `odm_dlkm` fingerprints identify SM-A315G. It also reports System SDK 37 against Vendor VNDK 31.

These are high-risk mismatches. The PR itself records that the image is not flash-ready, system capacity is unknown, runtime compatibility is unproven, and no physical-device boot test has been performed. MIFASK must not adopt this image or copy its cross-variant binary components. A matching exact SM-A315F stock AP/Vendor baseline and independently verified partition metadata are required.

PR #14 remains a draft focused on SELinux/kernel compatibility; its tests and GSI tooling do not establish a complete ROM build.

## CI interpretation and correction

MIFASK source-readiness run 48057488878 successfully completed upstream checkout, historical tree structural checks, and report artifact upload. Its final step intentionally returned exit 1 because UN1CA has no A31 target. This made the evidence/report workflow appear as a generic CI failure even though the blocker was correctly detected.

The workflow is being corrected to finish successfully while explicitly reporting `BLOCKED` and keeping ROM build eligibility closed. A future ROM build job must consume a separate fail-closed readiness output and must not run while the target is absent. This change does not relax any ROM or release gate.

MIFASK profile validation run 48057488843 completed successfully. No ROM/kernel artifact was produced.

## Required next evidence

1. Lawful exact SM-A315F stock AP firmware for CSC ECT / OJM baseline, with local SHA-256 records; do not upload proprietary images to the public repository.
2. Extracted, read-only boot, DTB, DTBO, vbmeta, super metadata, fstab and Vendor evidence from that exact package.
3. Full A31 target configuration, proprietary dependency inventory and licensing review.
4. Reproducible stock 4.14.186 build recipe and clean build result.
5. Runtime encryption/SDP, radio, camera, Wi-Fi, Bluetooth, SELinux and thermal validation on the exact SM-A315F.

No flashing, partition formatting, bootloader/recovery modification or release publication is authorized. No kernel build, ROM build or device boot is claimed.
