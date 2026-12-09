# Engineering Run 24 — upstream work-item and license reconciliation

Date: 2026-12-09

## Scope

Read-only inspection of the MIFASK repository, the current MT6768 porting-kit head and open pull requests, UN1CA branch heads, the Samsung A31 stock-kernel branch, the historical Android device tree, and MIFASK Actions execution.

## Findings

### Current upstream revisions

- UN1CA `sixteen` remains at `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`. No verified `target/a31` or SM-A315F target was established. It is not adopted as an A31 build target.
- MT6768 porting-kit `main` is `85ec41e7a37b8770160f78b7ebb640df5126daea`.
- GitHub compare from immutable A31 evidence `a888e4d0aea9d54e93e79c9132f1461596914f3c` to current main reports 3 commits ahead, 0 behind. The three commits are A41-specific ECCCI/PD, DPMAIF and flashlight/CMDQ fixes. They do not establish an A31 integration delta.
- Samsung `SM-A315F/A315FXXS5DXB1` remains at `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. Its actual branch head was checked and matches the reviewed pin.
- Historical A31 LineageOS device tree remains an Android 13 reference. Its proprietary-files manifest explicitly names A315FXXU1DVG8, not the recorded DXB1 baseline.

### Newly reviewed upstream work

**PR #19 — A31 Linux 6.6 source preflight** is open and draft. Its patch adds a read-only inventory workflow comparing the stock A31 4.14 source tree with a generic MT6768 Linux 6.6 base, plus an eBPF config check. It explicitly states that it does not build a kernel or create a flashable artifact. The inventory is useful as a future port-planning tool, but path-name presence is not API/ABI compatibility and cannot establish a bootable A31 6.6 kernel.

**PR #12 — A31 GSI porting engine** is open and draft. Its patch set continues system-image/GSI/EROFS processing and forensic tooling. It is not a complete Android ROM build and is not adopted as one.

Other open PRs include SELinux/linker audits and GSI compatibility work. They remain unmerged and are not silently imported into MIFASK.

### Licensing correction

GitHub repository metadata for the MT6768 kit reports SPDX `NOASSERTION`. Its README states that kernel patches are GPL-2.0 and scripts/documentation are provided as-is, but that statement does not prove a single blanket redistribution license for every file or dependency. MIFASK now records both facts and requires file-level license verification before reuse. No upstream source code or proprietary binaries were copied in this run.

### Stock kernel evidence

The pinned A31 `a31_defconfig` was fetched directly from the reviewed kernel commit. The actual configuration includes:
- `CONFIG_SDP=y`
- `CONFIG_FSCRYPT_SDP=y`
- `CONFIG_MMC_CRYPTO_LEGACY=y`
- `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`

This is static configuration evidence only. It does not prove Trustonic runtime compatibility, key preservation, or successful decryption of existing user data.

### MIFASK Actions

The push validation for commit `0611d302b6c71fa5fe3ab8a6ba882dfa8f96efdf` completed successfully:
- Run: [48249400139](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48249400139)
- Workflow: Validate MIFASK A31 project
- All seven substantive validation steps passed, including target contract, regression tests, pinned stock kernel storage/SDP audit, and SELinux enforcement source audit.
- No artifacts were generated. This was not a kernel or ROM build.

The workflow file is `.github/workflows/profile-validation.yml`; there is no `.github/workflows/ci.yml` at the current repository root.

MIFASK currently has no open issues. The porting-kit has eight open issues/PR entries, including the two draft work items above.

## Changes made

Updated `upstream-sources.yml` to record:
- Independently checked current branch heads.
- A31 evidence vs current MT6768 main comparison.
- PR #19 and PR #12 scope and non-release status.
- The upstream repository's GitHub `NOASSERTION` license metadata alongside the README's narrower claims.
- The unchanged stock kernel pin and static-only encryption evidence.

Commit: `04b24f24730e733cfd2bb32bf89905375828efce`.

## Build gate

A full Android 16 build remains blocked. No exact complete A31 device target, reproducible ROM manifest/build recipe, DXB1 AP image inspection, matched proprietary dependency set, verified partition/AVB mapping, or physical SM-A315F validation is available.

The next user-controlled input remains the authorized original SM-A315F DXB1 AP firmware package and CSC evidence for read-only inspection. Proprietary firmware must remain outside GitHub.

## Safety

No kernel build, full ROM build, image packaging, flashing, recovery modification, bootloader change, partition formatting, or release publication was performed. No proprietary binaries, secrets, or personal data were committed.
