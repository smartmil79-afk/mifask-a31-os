# Engineering run 12 — 8 December 2026

## Verified work

- Re-read the MIFASK README, device profile, upstream manifest, security auditor, tests, and GitHub Actions workflow.
- Rechecked the MIFASK main branch (only branch returned) and recent commit history. No open MIFASK issues were returned.
- Confirmed run 47996969075 completed successfully, including target-contract validation and the A31 defconfig security-auditor tests. It produced no artifacts.
- Current push validation run 48009796677 was still in progress at the time of this report.
- Re-fetched the pinned A31 kernel arch/arm64/configs/a31_defconfig at commit 7094c6dc05cfe30576d0f01bf0109bcc1c369ed5. The returned file blob is 9849f31fc26d57dd1ecb7fd448ad83d182d6a98b.
- The configuration contains CONFIG_SECURITY_SELINUX=y, CONFIG_DEFAULT_SECURITY="selinux", CONFIG_SDP=y, AES/XTS, F2FS, CONFIG_FSCRYPT_SDP=y, and critically CONFIG_ALWAYS_PERMISSIVE=y. Static SELinux support and an SELinux default therefore do not establish runtime enforcing mode.
- Rechecked branch names for UN1CA (sixteen), the MT6768 porting kit (main) and the stock A31 kernel (A315FXXS5DXB1). Their pinned reviewed commits remain the values in upstream-sources.yml.
- Read the porting-kit README at 7de4b276072cc44261bd154a9daf788084013523. It describes an Android 16 One UI 8 port using stock Android 12 vendor, but its repository says it holds patches/documentation rather than full kernel source, and describes GSI and kernel workflows separately. This is evidence of upstream bring-up, not a complete reproducible MIFASK ROM recipe.
- Read UN1CA README at 0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439; it describes the build system and GPL-3.0 project license, while dependencies can carry different licenses. It does not itself establish an A31 target in the reviewed branch.
- No open issues were returned for MIFASK or the reviewed porting-kit repository.

## Changes committed

1. 5318374b — require an explicit CONFIG_DEFAULT_SECURITY="selinux" when SELinux is enabled. The earlier audit allowed the setting to be absent.
2. c1f5ee88 — add regression coverage for the missing explicit SELinux default.
3. af32bc08 — correct device/device-profile.yml: stock runtime SELinux state is now not_independently_verified because CONFIG_ALWAYS_PERMISSIVE=y prevents inferring enforcing mode from SELinux symbols alone.

## Remaining blockers

- No complete, independently reviewed Android 16 SM-A315F target adapter and exact build manifest have been established.
- Stock Vendor/AP bytes are not independently acquired and re-hashed in the MIFASK build workspace.
- Boot, DTB, DTBO, vbmeta, fstab and partition metadata still require inspection from the exact AP firmware package and device evidence.
- The stock 4.14.186 kernel has not been reproducibly compiled from a clean environment.
- Runtime SELinux enforcing behavior, Samsung SDP, inline encryption, and encrypted-data mounting have not been validated on the handset.
- No complete ROM build or physical boot test has occurred.

## Next safe work

- Inspect the pinned kernel Kconfig definitions and boot-time code paths for CONFIG_ALWAYS_PERMISSIVE, CONFIG_SECURITY_SELINUX_DEVELOP, and Samsung SELinux controls before proposing any config change.
- Reproduce the unmodified stock kernel build with a digest-pinned toolchain and exact a31_defconfig.
- Continue static AP firmware and target-adapter research without importing proprietary blobs into the public repository.
- Keep flashing, partition writes, bootloader changes, and release publication disabled.


## Follow-on provenance work (18:06 WAT)

Added `tools/audit_upstream_readiness.py` and `tests/test_upstream_readiness_audit.py`. The source-readiness workflow now compares the observed branch heads against the immutable `reviewed_commit` values in `upstream-sources.yml`, and appends an informational drift table to the uploaded report. Drift never rewrites a pin or authorizes a build.

The parser was exercised locally: it extracted all three expected source pins, ignored unrelated source entries, and all three observed heads matched the reviewed pins:

- UN1CA `sixteen`: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`
- MT6768 porting kit `main`: `7de4b276072cc44261bd154a9daf788084013523`
- Historical A31 tree `thirteen`: `d6b9aefcc5799a78c5f25704663eb48fbb80411a`

The stock kernel branch remains at `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. MIFASK has no open issues or PRs. The MT6768 kit currently has open PRs #18, #17, #14, #13 and #12; none establishes a complete One UI A31 ROM target.

The historical proprietary list was re-read at the pinned tree commit and its header confirms A315FXXU1DVG8, not MIFASK's recorded A315FXXS5DXB1. The kernel workflow was also re-read and remains unsuitable as a stock reproducible recipe: experimental patches are enabled by default, failed patches may be skipped, compiler archive digest is not pinned, defconfig fallback can select unrelated config, and output is kernel-only AnyKernel packaging with device checking disabled.

The GitHub Actions connector returned no run for the latest workflow commit at inspection time. No fresh Actions pass is claimed. No kernel or ROM build was started; no proprietary firmware was committed; all device-write and release gates remain closed.
