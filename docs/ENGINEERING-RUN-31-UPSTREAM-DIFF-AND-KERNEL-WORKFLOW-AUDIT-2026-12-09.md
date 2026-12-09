# Engineering Run 31 — upstream diff and kernel workflow audit

Date: 2026-12-09

## Repository state

- MIFASK repository: `smartmil79-afk/mifask-a31-os`, default branch `main`.
- No open MIFASK issues or pull requests were returned by GitHub search.
- Latest observed MIFASK commit before this report: `74a10582272a6a3cab388c8bc10a6c7fdffb72e0`.
- Main validation run 200 (`48320337439`) completed successfully. All seven substantive validation steps passed. It produced no workflow artifacts. This is static validation, not a kernel or ROM build.

## Corrected upstream comparison

GitHub's compare endpoint for the MT6768 porting kit, base `a888e4d0aea9d54e93e79c9132f1461596914f3c` to `main`, returned:

- ahead: 8
- behind: 0
- changed paths in the response: exactly two
  - `.github/workflows/build-kernel.yml`: 155 additions, 51 deletions
  - `README.md`: 5 additions

Earlier MIFASK notes said that all intervening commits modified only the workflow. That wording was inaccurate: the compare response summarizes two changed paths, and the latest head commit itself is README-only. The manifest has been corrected.

## Samsung kernel workflow audit

Inspected `Mouhamad10/SM-A315F`, branch `A315FXXS5DXB1`, file `.github/workflows/build-a31-kernel.yml`, blob `936b24a9bf009bb958f48f9dfc2e5e0a1e0ca72e`.

The workflow is not an approved reproducible stock-kernel recipe because it:
- clones the A31 and A32 repositories without immutable commit IDs;
- downloads Clang 14 from a release URL without verifying a pinned checksum;
- enables OpenELA and BPF patching by default;
- permits failed patches to be skipped;
- infers the donor base commit using message heuristics;
- falls back to the first available defconfig if no A31 config is found;
- packages an AnyKernel ZIP and disables its device check.

These findings confirm the prior disqualification. Do not run this workflow as the MIFASK stock baseline and do not treat its ZIP as a ROM.

## Safety and integration status

The stock `a31_defconfig` remains an evidence reference, not a production-ready config. It includes `CONFIG_ALWAYS_PERMISSIVE=y`; static CI does not prove runtime SELinux enforcing. Preserve SDP and encrypted userdata while separately proving a production enforcement build. The DXB1 AP/CSC images are still required for read-only boot/DTB/DTBO/vbmeta/partition and proprietary dependency inspection. No proprietary files were added.

No kernel compilation, complete Android 16 build, or physical boot is claimed. No flashing, partition writes, recovery changes, bootloader changes, or release publication were performed.

## Next work

1. Obtain the authorized SM-A315F DXB1 AP and CSC evidence.
2. Establish image-derived partition, boot header, DTB/DTBO and AVB metadata.
3. Define a clean kernel build with immutable source/toolchain hashes and exact `a31_defconfig`, only after the recipe is independently validated.
4. Resolve production SELinux enforcement without breaking Samsung SDP or vendor ABI compatibility.

## Follow-up head check during this run

A fresh upstream pull-request listing showed PR #19 had advanced from the previously recorded head to `7024b17fdee22f0c1129e5dd93e0e259f286eb89` (still open and draft). The MIFASK manifest was updated to this exact head. The A31 stock-kernel branch was also rechecked through the GitHub branch endpoint and still resolves to `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.

The live MIFASK Actions list showed validation runs 201 and 202 in progress and run 203 queued at inspection time. Run 200 was independently inspected: all seven substantive steps succeeded and the run had no artifacts. No build result is inferred from these validation workflows.

## CI repair during this run

The first manifest correction introduced an unquoted colon inside a YAML plain scalar (`paths:` in the prose note). GitHub Actions runs 201, 202 and 203 failed at YAML parsing on line 32 before target tests could execute. Their job logs were inspected and all showed the same PyYAML `ScannerError`. This was a documentation/manifest syntax regression, not a device or kernel test failure.

The note has now been converted to a folded YAML block scalar, and the PR #19 head refresh was retained. Commit `9acfc67025a4b50ac45bf6d30523a96a3bb7c756` contains the correction. Fresh validation runs triggered by this correction were queued/in progress at the end of this run; they are not yet claimed as passing.
