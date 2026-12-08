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
