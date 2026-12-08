# Engineering run 15 — verified repository and CI snapshot (2026-12-08)

## Scope and method

Read the public GitHub repository metadata, recent commits, current workflow runs and job steps, artifacts, open pull requests, pinned upstream branch heads, the current UN1CA target directory listing, and the current MIFASK device profile, upstream manifest, kernel auditor and regression tests. No firmware binaries were downloaded and no device operations were performed.

## MIFASK repository state

- Repository: https://github.com/smartmil79-afk/mifask-a31-os
- Default branch: main
- Observed head: 3a93f0dd51b7d8013988764929bd67e4db8e7cfc
- Open issues: 0
- Recent head commit is unsigned (GitHub verification reports unsigned); source pinning does not imply signed provenance.
- Latest workflow run: 48025728610, completed successfully.
- Job: validate-project, conclusion success.
- Passing steps: device profile/source pins, target contract/firmware evidence boundaries, kernel defconfig security auditor tests.
- Run artifacts: none. This is metadata/test CI, not a kernel or ROM build.

## CI failure history and correction

Run 48025508280 failed in the security auditor test stage. Its log shows the secure-profile fixture omitted the newly required CONFIG_BLK_INLINE_ENCRYPTION and CONFIG_F2FS_FS_ENCRYPTION entries. This was a test-fixture regression, not a kernel build failure. The subsequent commit ba496994 corrected the fixtures; later runs 48025616400, 48025635350 and 48025728610 completed successfully. The current test fixture contains both settings. No additional code change was needed in this run.

## Upstream pins and current findings

- MT6768 A31 porting kit main: 7de4b276072cc44261bd154a9daf788084013523. Its latest commit is A41 ECCCI-related, not a new A31 ROM target. Open PRs include #18 (GSI provenance/linker audit), #14 (A31 SELinux/target-kernel compatibility), and #12 (GSI intake/evidence hardening). These do not establish a complete Samsung One UI ROM target.
- Samsung SM-A315F kernel branch A315FXXS5DXB1: 7094c6dc05cfe30576d0f01bf0109bcc1c369ed5. Latest listed upstream Actions runs on 5 December are failures; the kernel has not been independently built here.
- UN1CA branch sixteen: 0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439. Its target directory listing contains no a31 directory. No open PRs or recent Actions runs were returned by the queried endpoints.

## Evidence boundaries

The checked-in device profile correctly says the exact Android 12 Vendor image has not been independently acquired, runtime SELinux state is unverified, and Android 16 physical boot, encrypted-data mount, radio, camera, fingerprint and thermal validation have not been tested. The source manifest pins branch heads but does not prove those sources form a compatible build recipe.

The upstream kit README describes an Android 16 / One UI 8 effort using the stock Android 12 Vendor and describes the stock 4.14.186 kernel as the daily-driver baseline. These are upstream maintainer claims and bring-up references, not independent MIFASK build or device-validation results.

## Next gates

1. Reproduce the stock 4.14.186 build from the exact A31 source commit, exact defconfig and integrity-pinned toolchain before applying experimental patches.
2. Obtain the authorized AP firmware package and inspect boot, DTB, DTBO, vbmeta, fstab and partition metadata read-only; keep proprietary bytes outside the public repository.
3. Acquire the stock Vendor artifact into a controlled workspace and verify its SHA-256 locally against the published extraction evidence.
4. Implement and review a complete A31 Android 16 device target, proprietary dependency manifest, license inventory and exact build recipe before enabling a ROM build.
5. Keep flash, partition, bootloader, recovery and release-publication operations disabled until exact-device physical validation.

No kernel image, ROM image, successful boot, or physical-device test is claimed by this report.
