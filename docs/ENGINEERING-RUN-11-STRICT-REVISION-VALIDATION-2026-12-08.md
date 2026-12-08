# Engineering run 11 — strict upstream revision input validation

Date: 2026-12-08

## Work completed

The upstream-readiness auditor previously validated the manifest's reviewed pins as full 40-character lowercase SHA-1 values, but accepted the three observed revision arguments without equivalent validation. The CI workflow obtains these values from `git rev-parse`, so normal workflow input is already full-length; nevertheless, the auditor is also a standalone tool and should reject abbreviated, malformed, uppercase, or non-hex input rather than report it as ordinary upstream drift.

Added `validate_observed_sha()` and invoked it for the UN1CA, MT6768 kit, and historical A31 tree observed revisions. Added tests for a valid full revision and invalid abbreviated/non-hex/uppercase/overlong values.

Commits:
- `4f06ee985b6edde51930a3464701e075bd0412de` — Reject malformed upstream revision evidence.
- `da53fc626e7d5506a8c2ed7c7d8171c7fda0aa4c` — Test strict upstream revision evidence validation.
- `7f65f0496afff557aaad41a30426050627a603a3` — Add this engineering report.
- `b553e6605f6a007eaa337519ba279e63e5e7ef8a` — Link the report from README.

The test module now contains six test methods. The new tests are committed, but a fresh GitHub Actions run was not returned by the commit-run lookup at the time of this report. Do not treat them as CI-passed until a run completes.

## Repository and upstream review

- MIFASK default branch: `main`; latest commit verified during this run: `b553e6605f6a007eaa337519ba279e63e5e7ef8a`.
- MIFASK open issues: none returned.
- MIFASK open pull requests: none returned.
- Current source manifest pins remain:
  - UN1CA `sixteen`: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`
  - MT6768 porting kit `main`: `7de4b276072cc44261bd154a9daf788084013523`
  - Stock SM-A315F kernel `A315FXXS5DXB1`: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`
  - Historical A31 device tree `thirteen`: `d6b9aefcc5799a78c5f25704663eb48fbb80411a`
- GitHub branch searches confirmed the named branches exist for MIFASK, the kernel, and historical device tree. Branch search results did not expose commit SHAs, so this run does not claim fresh upstream head-SHA verification for those branches.
- The historical tree remains Android 13 reference-only and its proprietary extraction manifest identifies DVG8 blobs, not the recorded DXB1 vendor baseline.
- UN1CA remains blocked because no verified `target/a31` configuration is established. The MT6768 kit remains bring-up reference material, not a complete ROM builder.

## Build and safety decision

No ROM or kernel build was started. The required complete A31 Android 16 target, exact proprietary dependency set, matching stock AP/Vendor evidence, reviewed build recipe, and physical-device validation are still absent. No firmware, proprietary blobs, credentials, or personal data were added. Flashing, partition formatting, bootloader/recovery changes, and release publication remain disabled.

## Next work

1. Confirm the new tests in a completed GitHub Actions run.
2. Continue inspecting upstream commit diffs and workflow artifacts at immutable revisions.
3. Obtain the exact authorized SM-A315F stock AP package for offline/read-only analysis; record hashes and metadata only.
4. Verify boot image, DTB/DTBO, AVB/vbmeta, partition and fstab mappings before any build pipeline is enabled.
5. Keep the stock 4.14.186 kernel as the baseline; do not mix experimental 4.19 or A41-only changes into it.
