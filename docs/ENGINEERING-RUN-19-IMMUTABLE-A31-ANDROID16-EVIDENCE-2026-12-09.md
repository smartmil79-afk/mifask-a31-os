# Engineering run 19 — immutable A31 Android 16 evidence audit

Date: 2026-12-09

## Why this change was needed

The current MT6768 porting-kit branch contains an A41-specific delta. Its README and device-facts document still describe historical One UI 8 / Android 16 bring-up on the SM-A315F using stock vendor A315FXXS5DXB1. The earlier MIFASK source-readiness workflow compared the moving `main` branch head but did not independently validate the A31-specific evidence snapshot. This allowed branch-head drift and device-specific evidence to be conflated.

## Immutable A31 evidence source

- Repository: https://github.com/Mouhamad10/mt6768-a31-porting-kit
- A31 evidence commit: `a888e4d0aea9d54e93e79c9132f1461596914f3c`
- Current porting-kit branch head is inspected separately.
- Current main README identifies stock A315FXXS5DXB1 vendor and historical One UI 8 / Android 16 bring-up.
- The immutable device-facts document records Android boot header v2, 2048-byte pages, Android DT table, separate DTBO, F2FS inline encryption, AES-256-XTS/AES-256-CTS v1, Samsung /keydata and /keyrefuge, and SDP/MMC crypto kernel requirements.

These are upstream maintainer documentation claims. The audit checks that the pinned documents retain those claims; it does not independently inspect firmware bytes, reproduce the build, validate licenses of every dependency, or prove a physical boot.

## Changes committed

- Added `tools/audit_a31_bringup_evidence.py`, a fail-closed documentation evidence checker.
- Added four regression tests: complete evidence passes; missing DXB1 baseline, SDP requirement, or DTBO evidence fails.
- Pinned `a31_android16_evidence_commit` separately in `upstream-sources.yml`; the current `main` branch head remains independently drift-audited.
- Updated source-readiness CI to fetch the immutable evidence commit from the manifest, archive only README.md and docs/01-device-facts.md, and run the evidence checker.
- Added the tests to the main project validation workflow.
- Corrected source-readiness report wording: absence of `target/a31` in the inspected UN1CA branch does not negate the separate A31 One UI 8 bring-up evidence in the porting kit.

## CI status at report creation

Main validation run 148 (run ID 48207991412) had started. Checkout completed; profile/source-pin validation was still running when inspected. No fresh pass is claimed for this change set. Source-readiness workflow execution for the latest workflow commit was not yet returned by GitHub.

## Engineering decision

Historical A31 Android 16 bring-up evidence is now separately pinned and checked. This improves provenance but does not close ROM build eligibility. MIFASK still lacks independently acquired DXB1 AP/Vendor bytes, file-level proprietary dependency mapping, a complete reproducible end-to-end build recipe, and exact SM-A315F physical validation.

No kernel/ROM build was run. No proprietary binaries were added. No flashing, partition formatting, bootloader/recovery modification, or release publication is enabled.
