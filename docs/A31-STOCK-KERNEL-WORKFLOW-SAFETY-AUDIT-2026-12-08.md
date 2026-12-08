# Stock SM-A315F kernel workflow safety and reproducibility audit

Date: 2026-12-08

## Scope and evidence

Reviewed `.github/workflows/build-a31-kernel.yml` at the immutable Samsung kernel repository commit:

`Mouhamad10/SM-A315F@7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`

This is a static workflow review. No upstream workflow was dispatched and no kernel build was performed by this audit.

## Findings

1. **The workflow is experimental, not a stock-kernel recipe.** Its displayed name is "A31 Kernel — OpenELA + BPF 5.15". Both patch inputs default to true, and the OpenELA input explicitly describes a 4.14.186 to 4.14.357 transition. This is not evidence of an unmodified stock 4.14.186 build.
2. **Patch failures can be silently bypassed.** The `skip_failed` input defaults to true. A patch application failure can therefore be counted as skipped while the job continues. A successful final compiler step would not prove that the intended patch set was completely applied.
3. **The source checkout is not immutable.** The workflow clones the A31 repository without checking out the reviewed commit and clones a separate A32 repository without a pinned commit. It also derives a candidate patch base heuristically from commit messages, with a fallback to one of the last 20 commits.
4. **The toolchain is not integrity-pinned.** Clang is downloaded from a release URL without a recorded SHA-256 or signature verification in the workflow.
5. **Defconfig selection has an unsafe fallback.** It searches for a name matching a broad device regex, then falls back to the first file in `arch/arm64/configs`. The selected file is not required to equal `a31_defconfig`.
6. **The resulting artifact is kernel-only.** It packages an AnyKernel ZIP, not a complete Android ROM. The workflow changes `do.devicecheck=1` to `do.devicecheck=0`, removing a device guard. This package must not be treated as a validated SM-A315F release.
7. **Artifact checks are insufficient for ROM claims.** The workflow checks for `Image.gz-dtb` or `Image.gz`; it does not establish matching boot header, DTB/DTBO, AVB, partition metadata, vendor compatibility, encryption/SDP preservation, or physical boot.

## MIFASK decision

Do not reuse this workflow as the reproducible stock-kernel pipeline and do not consume its AnyKernel ZIP as a ROM component. Keep the stock 4.14.186 source pin as a reference only until a separate clean recipe is independently specified and reproduced.

A future clean kernel pipeline must:
- checkout the exact reviewed A31 source SHA and record it in the build provenance;
- use the verified A31 `a31_defconfig` explicitly, failing if absent;
- pin the compiler/toolchain by immutable release and verified digest;
- apply no experimental patch series by default;
- fail closed on every patch error (preferably no patches at all for the stock baseline);
- preserve device checks in any optional packaging;
- emit the raw kernel build output, final `.config`, tool versions, build logs and SHA-256;
- make no ROM, bootability or daily-driver claim based on kernel compilation alone.

## Current blocker

The exact authorized SM-A315F stock AP package and CSC-specific firmware evidence remain unavailable to this engineering workspace. Until image-level boot/DTB/DTBO/AVB, partition, vendor, encryption and SDP mapping is verified, a complete Android 16 target and ROM build remain blocked.

No proprietary firmware, secrets or personal data were added. No flashing, partition formatting, bootloader or recovery modification, or release publication was performed or enabled.
