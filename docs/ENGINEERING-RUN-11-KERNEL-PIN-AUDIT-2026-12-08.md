# Engineering run 11 — stock kernel source-pin coverage

Date: 2026-12-08

## Finding

The source-readiness auditor compared immutable reviewed pins for UN1CA, the MT6768 porting kit, and the historical A31 Android device tree, but omitted the Samsung SM-A315F stock kernel even though `upstream-sources.yml` records that kernel as a first-class source dependency. This left the most important 4.14.186 baseline outside the automated branch-drift report.

The manifest identifies:
- Repository: `Mouhamad10/SM-A315F`
- Branch: `A315FXXS5DXB1`
- Reviewed commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`

The upstream commit listing inspected on 2026-12-08 still resolves this branch to that commit. The upstream kernel workflow is not a reproducible stock build recipe: it defaults to experimental OpenELA/BPF patching, permits failed patches to be skipped, selects a fallback defconfig when no A31 match is found, and produces an AnyKernel kernel ZIP rather than a ROM. It also disables the package device check. MIFASK does not adopt that workflow.

## Changes committed

- Extended `tools/audit_upstream_readiness.py` to require and validate a full 40-character observed stock-kernel SHA and include it in the immutable reviewed-pin comparison.
- Added a regression test proving that the stock kernel manifest entry is extracted.
- Extended `rom-source-readiness.yml` to fetch the exact `A315FXXS5DXB1` branch head, record its commit in the report, and pass it through the auditor.
- Corrected the shell continuation in the workflow invocation.

## Verification boundary

The latest completed main-project validation before these changes was run **48132595993**, validation #119, completed successfully. Its job steps included device/source pins, target-contract checks, kernel/SELinux regression tests and the pinned SELinux source audit. It produced no artifacts. This run predates the stock-kernel pin coverage commits.

GitHub returned no push-triggered workflow run for the latest source-readiness workflow fix at the time of this report. Therefore the new kernel-pin workflow integration is committed but its fresh Actions execution is **not yet verified**. No local test execution or kernel compilation is claimed.

## ROM blockers unchanged

- UN1CA branch `sixteen` has no verified `target/a31` directory.
- Historical A31 LineageOS tree is an Android 13 reference and requires proprietary vendor configuration.
- Its proprietary file list identifies `A315FXXU1DVG8`, which does not match the reported `A315FXXS5DXB1` firmware baseline.
- Exact stock AP firmware and image-level boot, DTB, DTBO, vbmeta, partition, Vendor/ODM, encryption and Samsung SDP evidence remain unavailable.
- No complete Android 16 SM-A315F target or exact ROM build recipe is verified.

No proprietary binaries were added. No build, boot, flash or device write was performed. ROM compilation and publication remain gated.
