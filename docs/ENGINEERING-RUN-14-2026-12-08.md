# Engineering run 14 — 8 December 2026

## Direct source inspection

Re-read the MIFASK profile, validation workflow, source-readiness workflow, pinned A31 defconfig, and Samsung SELinux Kconfig/Makefile/hooks at the reviewed source revision.

A31 kernel source:
- Repository: https://github.com/Mouhamad10/SM-A315F
- Branch: `A315FXXS5DXB1`
- Reviewed commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`
- Defconfig: `arch/arm64/configs/a31_defconfig`

The actual defconfig contains:
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y`
- `CONFIG_F2FS_FS=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`
- `CONFIG_SDP=y`
- `CONFIG_CRYPTO_AES=y`
- `CONFIG_CRYPTO_XTS=y`
- `CONFIG_SECURITY_SELINUX_DEVELOP=y`
- `CONFIG_ALWAYS_PERMISSIVE=y`
- `# CONFIG_ALWAYS_ENFORCE is not set`

The previous MIFASK auditor required generic AES/XTS and F2FS, but did not explicitly require the two configuration switches for inline block encryption and F2FS encryption. This was an audit coverage gap, not evidence that the stock kernel lacked those features.

## Changes committed

1. `c8ed4845` — extend the read-only defconfig auditor to require `CONFIG_BLK_INLINE_ENCRYPTION` and `CONFIG_F2FS_FS_ENCRYPTION`.
2. `1a4ebcd2` — add these prerequisites to the regression fixtures and test that their absence is reported.
3. `ba496994` — correct the regression fixtures so the passing profile includes all newly required settings and the negative profile deliberately omits them.

The auditor remains static. Presence of these symbols does not prove that Samsung SDP, inline-crypto hardware, F2FS encryption, credential/key handling, or existing encrypted user data work at runtime.

## SELinux interpretation

The pinned stock defconfig enables `CONFIG_ALWAYS_PERMISSIVE=y` and SELinux development mode. The Samsung Makefile has a conditional production define for `CONFIG_ALWAYS_ENFORCE` under a specific set of Android build variables. This conditional path is not a reason to claim the unmodified defconfig is enforcing. The exact build invocation, preprocessed compiler flags, final kernel, boot command line, policy load, and runtime state must all be verified before claiming enforcing mode.

## Workflow and CI

The project validation workflow is `.github/workflows/profile-validation.yml` (not `validate.yml`). The last inspected fully completed run was `48009796677`, with all three steps successful. The GitHub connector did not return a run associated with the latest test commit during this review; the new changes therefore remain awaiting fresh CI confirmation.

The source-readiness workflow currently fetches the named upstream branch heads at execution time and records the resulting SHAs in its report. It is an observation workflow, not a reproducible pinned-source build. Do not confuse its branch tracking with the immutable reviewed pins in `upstream-sources.yml`.

## Remaining blockers

- No complete reviewed Android 16 SM-A315F device target or exact ROM manifest.
- No locally acquired and independently hash-verified stock AP/Vendor workspace.
- No complete AP boot/DTB/DTBO/vbmeta/fstab and live partition evidence.
- No clean reproducible stock 4.14.186 kernel build.
- No physical-device test of Android 16, SELinux enforcement, Samsung SDP, F2FS encryption, or encrypted-data preservation.

No firmware, proprietary blobs, secrets, or user data were added. No flashing, formatting, bootloader or recovery changes, or release publication were performed.


## Additional upstream kit README review

A fresh read of the current MT6768 A31 porting-kit README adds useful context:
- Its maintainer describes the kit as developed while bringing up an Android 16 / One UI 8 port using the stock Android 12 vendor.
- It labels the Samsung A31 4.14.186 tree as the daily-driver kernel source.
- Its 29-patch A31 kernel stack is specifically based on a separate Xiaomi `fire` 4.19.325-cip tree, not the stock Samsung 4.14.186 tree.
- The README documents a GSI port workflow and a produced GSI artifact, while explicitly stating that artifact was not physically boot-tested in the recorded run.
- The kit README also describes a TWRP-flashable fstab workaround for a modified GSI/vendor pairing. That is not evidence that the untouched stock vendor or encrypted user data can be safely altered by MIFASK.

This is stronger evidence that an Android 16/One UI 8 A31 effort exists upstream, but it does not supply MIFASK with a reviewed, legally reusable, immutable, end-to-end full-ROM build recipe. Do not transplant its 4.19 patch stack onto the 4.14.186 baseline, and do not treat its GSI artifact as a complete ROM or validated boot.

Upstream reference: https://github.com/Mouhamad10/mt6768-a31-porting-kit
