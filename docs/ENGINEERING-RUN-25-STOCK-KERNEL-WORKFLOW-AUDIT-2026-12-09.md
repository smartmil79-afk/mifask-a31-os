# Engineering run 25 — stock kernel workflow reproducibility audit

Date: 2026-12-09

## Finding

The Samsung source branch `A315FXXS5DXB1` remains pinned at `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. Its `.github/workflows/build-a31-kernel.yml` exists, but inspection shows it is not a reproducible, clean stock 4.14.186 build recipe.

Source: [upstream A31 kernel workflow](https://github.com/Mouhamad10/SM-A315F/blob/A315FXXS5DXB1/.github/workflows/build-a31-kernel.yml)

## Specific blockers found in the workflow

1. **Unpinned source checkout:** it clones the A31 kernel URL without checking out the recorded branch SHA. The workflow's environment points to `SN-Abdullah-Al-Noman/SM-A315F`, not the reviewed `Mouhamad10/SM-A315F` source ref.
2. **Unpinned donor tree:** it clones the A32 Lucreticus repository without a commit SHA and mines its history for candidate patches.
3. **Non-baseline patch defaults:** OpenELA and BPF patch options default to true, so the default execution is not an unmodified 4.14.186 baseline.
4. **Failure masking:** `skip_failed` defaults to true, allowing failed patches to be skipped while compilation continues.
5. **Ambiguous defconfig selection:** it searches for a matching filename and falls back to the first config in the directory if none is found. It does not require the exact `a31_defconfig`.
6. **Toolchain provenance:** Clang is downloaded from a release URL without a recorded archive digest in this workflow.
7. **Packaging scope:** it packages an AnyKernel ZIP, and edits the package script to disable device checking. This is not a complete ROM and is not acceptable for MIFASK's release path.

The workflow may be useful as an experimental patch/build convenience, but a green result from it would not prove an immutable, unmodified stock kernel build. It must not be used as the MIFASK baseline pipeline.

## MIFASK decision

Do not trigger or import this workflow. Build a separate, non-flashing kernel verification job only after its exact source and toolchain are pinned. That job must:

- checkout the exact Samsung source SHA;
- use exactly `arch/arm64/configs/a31_defconfig`, failing if absent;
- build with no donor patches or silent patch skips;
- record compiler/toolchain version and archive digest;
- retain build logs and kernel build metadata;
- produce a clearly labelled non-flashable engineering artifact, not a ROM release.

The full Android 16 ROM pipeline remains gated on the complete target, authorized DXB1 AP inspection, Vendor/ODM mapping, source licensing and exact-device validation.

## New Linux 6.6 research boundary

Upstream MT6768 porting-kit PR #19 remains a draft at `3070cd61e80a8ebd1cfca42ac62313a718263d19`. Its source preflight is stage 0 only; A31 board DTS, S2MU106 power/USB, Samsung panel, touch and boot integration remain unimplemented. Keep 6.6 separate from the 4.14.186 baseline.

## Current MIFASK CI

Validation #173 (`48258090397`) passed all static source, target-contract, Kconfig/SDP and SELinux checks and produced no artifacts. New validation runs were triggered by the source manifest and report commits; they were queued/in progress at the time of this review. No kernel or ROM build is claimed.

## Outstanding user-controlled evidence

The exact authorized SM-A315F DXB1 AP package and CSC evidence are still required for read-only boot/DTB/DTBO/vbmeta/partition and proprietary dependency inspection. Do not commit firmware bytes or secrets.

No flashing, bootloader/recovery modification, partition formatting or release publication is enabled.
