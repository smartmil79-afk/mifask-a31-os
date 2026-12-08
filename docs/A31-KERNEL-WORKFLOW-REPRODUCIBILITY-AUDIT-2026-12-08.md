# A31 kernel workflow reproducibility and safety audit — 8 December 2026

## Scope

Read-only review of `Mouhamad10/SM-A315F` branch `A315FXXS5DXB1`, commit
`7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`, file
`.github/workflows/build-a31-kernel.yml`. The source file was fetched from that
immutable ref. This is a workflow review, not a kernel build.

Source: [upstream workflow](https://github.com/Mouhamad10/SM-A315F/blob/A315FXXS5DXB1/.github/workflows/build-a31-kernel.yml)

## Findings

1. **The workflow does not build from the pinned kernel repository.** Its
   `A31_REPO` points to
   `SN-Abdullah-Al-Noman/SM-A315F`, not the reviewed
   `Mouhamad10/SM-A315F` repository. It clones that URL without a branch or
   commit, so the actual source is the remote default branch at run time.
2. **The donor source is mutable.** `A32_REPO` points to
   `stardustps/kernel_samsung_mt6768-lucreticus` and is cloned without a
   ref/SHA. Its commit history is then heuristically classified to generate
   OpenELA and BPF patch lists. No reviewed compatibility mapping proves those
   commits are appropriate for the A31 baseline.
3. **Patch failure can be silently tolerated.** Both patch groups default
   `skip_failed` to true. The fallback `patch -p1 --fuzz=5` path stages all
   changes and uses `git commit ... || true`; a failed commit can therefore
   be logged as a successful patch application. A build can continue with a
   partial patch set.
4. **Defconfig selection is heuristic.** The workflow searches names matching
   `a31|a315|mt6768|m21|m31`, then falls back to the first config in the
   directory. It does not assert the exact A31 `a31_defconfig` file.
5. **Toolchain provenance is incomplete.** Clang is downloaded from a named
   release URL without a checked-in SHA-256 or signature verification. The
   workflow does print `clang --version`, but that is not integrity
   verification.
6. **Artifact scope is kernel-only.** The output is an AnyKernel3 ZIP plus a
   kernel image. It does not build Android system/vendor/product images,
   a device target, a complete ROM, or prove boot-image/DTBO/AVB compatibility.
7. **The workflow modifies the cloned source tree.** It applies generated
   patches and creates commits inside the ephemeral checkout. This does not
   modify the upstream repository, but the exact resulting patch series is
   dependent on mutable donor history and run inputs.

## Reproducibility decision

**Do not use this workflow as MIFASK's reproducible kernel or ROM build recipe.**
Do not trigger it with the default patch options as a release candidate. Its
successful completion, if any, would only establish a kernel-package result
from the workflow's actual unpinned inputs; it would not establish a complete
SM-A315F Android 16 ROM.

A safe replacement must:
- fetch the exact A31 repository and immutable commit used in the reviewed
  source manifest;
- assert `arch/arm64/configs/a31_defconfig` exists and invoke that exact
  defconfig (no fallback);
- pin the compiler archive by digest and record compiler version;
- make optional patch series explicit, immutable, separately reviewed inputs;
- fail closed on any patch failure and reject fuzzy/partial application;
- record the final source tree SHA, config SHA, toolchain SHA, build command,
  environment and output hashes;
- build and label a kernel artifact separately from any full ROM;
- never package or publish a flashable artifact before exact-device validation.

## Verified A31 baseline facts

The reviewed branch contains `arch/arm64/configs/a31_defconfig`, whose header
identifies Linux/arm64 4.14.186. The config sets
`CONFIG_CROSS_COMPILE="aarch64-linux-android-"` and a vendor local version.
This confirms the presence of an A31-named configuration in that source tree;
it does not prove that the workflow above selects it or that the kernel builds.

The pinned branch head remains
`7094c6dc05cfe30576d0f01bf0109bcc1c369ed5` as observed on 8 December 2026.
The porting-kit `main` branch head is `7de4b276072cc44261bd154a9daf788084013523`;
its latest commit is A41-specific and is not imported as A31 evidence.

## Remaining gates

- Reproduce a clean, unpatched stock 4.14.186 build from the immutable A31
  source commit with an integrity-pinned compatible toolchain.
- Independently inspect the AP archive's boot, DTB/DTBO, vbmeta and partition
  metadata; the currently recorded discovery report alone does not provide
  that full binary inventory.
- Verify the complete Android 16 A31 target adapter, proprietary dependency
  mapping, source licenses and build manifest before any ROM build.
- Keep flashing, partition writes, bootloader/recovery changes and release
  publication disabled pending physical validation on the exact SM-A315F.

