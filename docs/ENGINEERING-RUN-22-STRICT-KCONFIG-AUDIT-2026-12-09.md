# Engineering run 22 — fail-closed Kconfig parsing and CI verification

Date: 9 December 2026

## Verified baseline

- MIFASK head before this change: `bf14fcf2d60ca3102f35561a130537879a146326`.
- Stock kernel repository: `Mouhamad10/SM-A315F`.
- Branch: `A315FXXS5DXB1`.
- Reviewed kernel commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- Exact source file inspected: `arch/arm64/configs/a31_defconfig`.
- The six required SDP, MMC crypto, inline encryption and F2FS options are present as enabled assignments in that pinned file.

## New audit defect corrected

The previous auditor used substring presence checks for required Kconfig lines. That can accept an ambiguous configuration if an enabled line is accompanied by a conflicting duplicate, for example `CONFIG_SDP=y` followed by `# CONFIG_SDP is not set`, or a second assignment with a different value.

The auditor now parses active and disabled Kconfig assignments by key and requires exactly one assignment with the expected value for every required safety-critical option. Duplicate, disabled, missing and non-`y` assignments fail closed.

Four regression cases were added: conflicting disabled duplicate, conflicting active duplicate, non-`y` value and the existing valid configuration. The tests are part of the source-readiness and main validation workflows.

## CI evidence before this change

- Main validation run [#159](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48226244124): completed successfully; all listed validation steps passed.
- Source readiness run [#30](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48226244089): completed successfully; all listed steps passed, including upstream checkout, immutable evidence audit, source-pin comparison and report upload.
- Source-readiness artifact SHA-256: `5a9cd0c4fcb434362deacb1be3cf30c0f387e2b424b4efa8aa7fe1ed943c269a`. It is a 1,054-byte readiness report, not a firmware artifact.
- No artifacts were produced by main validation #159.

## Current source observations

- MT6768 kit branch head remains `7de4b276072cc44261bd154a9daf788084013523`; its latest commit is an A41-specific ECCCI/PD correction. The immutable A31 bring-up facts remain pinned separately at `a888e4d0aea9d54e93e79c9132f1461596914f3c`.
- Samsung A31 kernel branch head remains `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- UN1CA reviewed fork pin remains `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; MIFASK's readiness workflow continues to report no verified `target/a31`.
- The historical LineageOS tree remains an Android 13 reference with a DVG8 proprietary manifest, not a DXB1 extraction recipe.
- The porting kit's draft GSI/Vendor PR material remains unsuitable as a complete ROM recipe. In particular, the reported A315G module fingerprints in an A315F-labelled donor are a cross-variant warning, not a donor approval.

## Commits

- `4f1c24c78d13862ef486f7f80090e6bcaa170362` — strict Kconfig assignment parser.
- `c66d2dc46ff041d1e9696a81eacd97c72e812d1e` — duplicate/conflict regression tests.

Fresh Actions runs triggered by these commits must complete before this revision is marked CI-verified.

## Remaining blockers

- Exact authorized SM-A315F DXB1 AP package and CSC evidence have not been supplied for local, read-only byte inspection.
- AP/Vendor image hashes, boot header, DTB/DTBO, vbmeta/AVB and exact partition geometry remain unverified locally.
- DXB1 proprietary dependency extraction and licensing reconciliation remain incomplete; DVG8 historical blobs are not approved.
- Reproducible stock 4.14.186 kernel compilation has not been demonstrated.
- No complete MIFASK Android 16 device target, full ROM build, or physical boot has been demonstrated.

No firmware or other proprietary binary was added. No flashing, formatting, bootloader/recovery modification, or release publication was performed or enabled.
