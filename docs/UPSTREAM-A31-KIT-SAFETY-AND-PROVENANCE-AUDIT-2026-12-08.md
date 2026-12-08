# Upstream A31 kit safety and provenance audit — 2026-12-08

## Scope

Reviewed the current `Mouhamad10/mt6768-a31-porting-kit` README at branch head `7de4b276072cc44261bd154a9daf788084013523`, MIFASK's current target specification and target contract, the current source-readiness workflow, recent commits, and GitHub Actions run `47909900448` including its job and decoded log. This is a read-only source review. No device operation was performed.

## Important separation of source projects

The kit README describes several distinct codebases:

- Stock Samsung A31 kernel: `Mouhamad10/SM-A315F`, branch `A315FXXS5DXB1`, Linux 4.14.186.
- A separate experimental 4.19 A31 port: Xiaomi `fire` base plus the kit's 29-patch stack.
- One UI 8 ROM work: `Mouhamad10/UN1CA`, branch `sixteen`, using the stock Android 12 Vendor according to the maintainer.
- Historical LineageOS device configuration: a different repository, `Galaxy-MT6768/android_device_samsung_a31`, whose inspected `BoardConfig.mk` inherits `device/samsung/mt6768-common/BoardConfigCommon.mk`, selects `a31_defconfig`, asserts `a31`, and includes `vendor/samsung/a31/BoardConfigVendor.mk`.

These are useful references but are not a single verified, reproducible ROM manifest. Do not conflate the kit's experimental 4.19 patch stack with the stock 4.14.186 baseline or assume the historical LineageOS device tree is compatible with One UI 8.

## Safety finding: upstream recovery-flashing instructions are not adopted

The kit README's “Start here” section instructs users to test a kernel by writing it to the recovery partition and refers to a recovery-flashable ZIP. It also documents a vendor fstab patcher and a TWRP ZIP that changes an entry in an already-flashed Vendor partition.

Those are device-write procedures. MIFASK's automation policy explicitly prohibits automated flashing, recovery modification, partition writes, or vendor mutation. This audit does not endorse those instructions and MIFASK will not copy or automate those scripts/ZIPs. Any future manual device test requires a separate, user-controlled, exact-device recovery plan and verified partition mapping; it is outside the current build pipeline.

## Reproduced upstream build failure

Porting-kit Actions run [47909900448](https://github.com/Mouhamad10/mt6768-a31-porting-kit/actions/runs/47909900448) completed with failure. Its job shows:

- Kernel source fetch succeeded.
- The A31 patch-stack step was skipped.
- The workflow proceeded through A41 compatibility/incremental-state steps.
- `Image.gz` compilation failed in `drivers/sensorhub/comm/shub_iio.c`: `struct iio_dev` has no member named `driver_module`.
- Packaging, boot-image repacking and artifact upload steps were skipped.

This run therefore is not evidence of a successful A31 4.14.186 build. The log also records a separate driver build failure path; the first fatal diagnostic above is sufficient to explain the failed job. The latest kit commit reviewed is A41-specific, so the failed run must not be described as a clean stock A31 baseline build.

The kit's ELF-audit comparison and A31 GSI Port Engine workflows on the same commit completed successfully, but those are tooling tests, not kernel or ROM builds.

## MIFASK readiness workflow review

MIFASK's `.github/workflows/rom-source-readiness.yml` clones the current UN1CA `sixteen` and kit `main` heads, resolves each to a commit SHA, and checks whether `target/a31` exists. It then fails closed when absent. This is a source-presence gate only; it does not validate a full target, dependencies, firmware, licensing, or build recipe. The dynamically resolved SHAs should continue to be recorded in every report; no ROM build should be triggered by this workflow.

## Verified MIFASK CI snapshot

The latest run tied to MIFASK commit `4636a403c26520314b65839e19da4a501aef68c3` is run `48038605661`, completed successfully (run number 83). This is the metadata/contract/security-test workflow. It is not a kernel or ROM build and produced no claimed ROM artifact.

MIFASK currently has zero open issues and zero open pull requests.

## Remaining gates

1. Reproduce the unmodified stock 4.14.186 kernel using the exact source, `a31_defconfig`, and digest-pinned toolchain; do not use the kit's A41 workflow as proof.
2. Acquire authorized stock AP firmware and verify its SHA-256 in a controlled workspace. Inspect boot header, kernel placement, DTB/DTBO, vbmeta, fstab and exact partition map read-only.
3. Reverify the Android 12 Vendor bytes locally and preserve the F2FS, inline-crypto, Samsung SDP, `keydata` and `keyrefuge` requirements.
4. Implement a complete A31 Android 16 target only after installer behavior, dependency extraction, license inventory, OTA strategy and build manifest are independently reviewed.
5. Keep all device writes and release publication disabled until exact SM-A315F hardware validation.

## Result

No MIFASK kernel image, complete ROM, successful Android 16 boot, or physical-device test is claimed. The upstream kit is a valuable research collection, but its GSI, experimental kernel and recovery-writing procedures are not a safe substitute for MIFASK's gated, reproducible ROM process.
