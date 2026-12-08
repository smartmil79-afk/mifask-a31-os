# Engineering run 13 — 8 December 2026

## Repository and upstream review

- MIFASK default branch: `main`; no other branch was returned.
- MIFASK open issue search: no open issues returned.
- Latest inspected MIFASK commits include the SELinux audit updates and the report commit `baca165cdba55ae2843f09e3bc2f56bf225c96b1`.
- UN1CA branch `sixteen` remains at `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; recent commit search shows no newer commit.
- MT6768 A31 porting-kit `main` remains at `7de4b276072cc44261bd154a9daf788084013523`. Its latest change is A41-specific; the preceding A31-related commit is `a888e4d0aea9d54e93e79c9132f1461596914f3c`.
- SM-A315F kernel branch remains at `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. Recent history shows the kernel workflow additions but no newer stock-kernel source commit.
- The last verified MIFASK run `48009796677` completed successfully across profile/source-pin, target-contract, and defconfig-auditor steps. It produced no artifacts.

## New source-level SELinux finding

Inspected the pinned A31 kernel's `security/selinux/Kconfig`, `security/selinux/Makefile`, and `security/selinux/hooks.c`.

- `CONFIG_SECURITY_SELINUX_DEVELOP` defaults to enabled in Kconfig. Its help explicitly states that development mode starts permissive unless `enforcing=1` is supplied, and permits runtime toggling through selinuxfs.
- `ALWAYS_ENFORCE` and `ALWAYS_PERMISSIVE` are distinct Kconfig options. `ALWAYS_PERMISSIVE` prevents enforcing mode.
- The Samsung SELinux Makefile conditionally adds the `CONFIG_ALWAYS_ENFORCE` C define only when all of these conditions hold: VTS is false, build variant is `user`, product-ship is true, and SELinux-enforce is true.
- The hooks implementation uses this define to force enforcing state in relevant paths.

Therefore a defconfig audit alone cannot prove production enforcement. The exact Android build invocation and runtime state must be verified.

## Changes committed

1. `e3e5fc61` — flag SELinux development-mode permissive fallback for review.
2. `45c13cad` — add regression test for development-mode enforcement evidence.
3. `9679b4c8` — document Kconfig, Makefile and hooks source findings.
4. `baca165c` — link the audit from README.

Audit: [A31 SELinux development-mode and production-enforcement audit](A31-SELINUX-DEVELOP-ENFORCEMENT-AUDIT-2026-12-08.md).

## CI status for this run

The GitHub Actions API did not return a workflow run associated with the final documentation commit at the time of inspection. Do not infer that the latest change passed CI. The earlier run `48009796677` is green but predates these changes.

## Remaining blockers

- No complete, independently reviewed Android 16 SM-A315F target adapter or exact ROM build manifest.
- No local, byte-verified stock AP/Vendor firmware workspace.
- Boot, DTB, DTBO, vbmeta, fstab and live partition evidence remain incomplete.
- No clean reproducible stock 4.14.186 kernel compilation.
- Production SELinux enforcement requires the exact build variables, final kernel configuration/preprocessor evidence, and physical-device runtime verification.
- Samsung SDP and encrypted user-data mounting remain untested on the exact handset.
- No full ROM build or Android 16 physical boot test has occurred.

## Next safe work

- Audit the complete kernel defconfig for the actual SELinux development and always-permissive symbols; establish a separate candidate configuration only after validating Samsung's production build integration.
- Obtain and locally hash-check the authorized stock firmware artifact; inspect AP boot/DTB/DTBO/vbmeta and fstab without modifying the handset.
- Reproduce the stock kernel build with immutable toolchain and source inputs before changing kernel code.
- Keep device writes, flashing, partition formatting, bootloader changes, and release publication disabled.


## Follow-up engineering run — upstream pin CI hardening (8 December 2026)

The current main head was inspected along with the pinned upstream references. The manifest pins remain UN1CA `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`, MT6768 kit `7de4b276072cc44261bd154a9daf788084013523`, stock kernel `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`, and historical A31 tree `d6b9aefcc5799a78c5f25704663eb48fbb80411a`. No open MIFASK issues or pull requests were returned. The newest kit commit remains A41-specific; the kernel and historical A31 tree have no newer commits in the inspected recent history.

### CI changes made

- Added negative tests for short, non-hex and missing reviewed pins.
- Ensured changes to the upstream auditor and its tests trigger source-readiness CI.
- Added the pin-auditor tests as an explicit source-readiness step.
- Corrected shell line-continuation escaping in the source-readiness workflow.
- Added the pin-auditor regression suite to the main project validation workflow.

Commits:
- `a5c441580f447c51520fd3519af7c7a252deda81`
- `78bc1355bb979aec4e02b7de84fb9abd3c964b68`
- `87f2dca449757b02e83e3394e4ca07b4a7b9ddc7`
- `9dc8f6b92b6e9133a9c657cba14403082f2e7915`
- `91d5f85068cf34860ef924bd44ad7c58cca74ca9`

The latest confirmed completed validation before these edits was run `48114533533`, successful. No workflow run was returned for the latest commits at inspection time; therefore the new tests and workflow changes are not yet claimed as CI-passed.

The ROM build remains closed: no complete Android 16 A31 target is verified, no clean reproducible stock kernel build is demonstrated, and the historical proprietary baseline mismatch (DVG8 versus the recorded DXB1 baseline) remains unresolved. No firmware was committed and no device writes or release publication are enabled.
