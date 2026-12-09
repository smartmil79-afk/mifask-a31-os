# Engineering Run 27 — Vendor provenance and cross-variant compatibility gate

Date: 2026-12-09

## Work performed

Inspected the MIFASK default branch, latest completed main validation, source-readiness workflow, target contract, contract validator, upstream branch heads, commit comparison and open MT6768 porting-kit pull requests.

The latest MIFASK main commit before this run was `2a0a0a1d2b1279d9605a9b4f5185d04cde7be711`. Main validation run `48277957612` completed successfully: all nine steps passed, including device/source pin validation, target contract, regression tests, pinned SDP/storage audit and pinned SELinux enforcement audit. It produced no artifacts. MIFASK main has one branch, no open issues and no open pull requests.

## Upstream head reconciliation

The MT6768 porting-kit `main` branch now resolves to `7690426bf8159c53bacdf39456c87630df63803b`, not the older manifest value `85ec41e7`. Comparison against immutable A31 evidence `a888e4d0aea9d54e93e79c9132f1461596914f3c` reports five commits ahead and zero behind. All five intervening commits touch only `.github/workflows/build-kernel.yml`; the workflow is explicitly A41-oriented, defaults to an A41 source/ref and `a41_defconfig`, and disables its A31 patch step. This is not a new A31 build recipe.

The open upstream PR review includes:
- PR #19: draft Linux 6.6 source preflight, not a completed A31 port.
- PR #12: draft GSI/EROFS and system-image tooling, not a complete ROM builder.
- PR #13: evidence-gated Lumi vendor/GSI bridge with important cross-variant and runtime ABI caveats.
- PR #14: draft SELinux and target-kernel feature compatibility work.

## New vendor compatibility blocker from PR #13

PR #13 reports that an image labelled SM-A315F contains `vendor_dlkm` and `odm_dlkm` module fingerprints identifying SM-A315G. It also reports System SDK 37 against Vendor VNDK 31 (six-level gap). A matching VNDK 31 APEX is reported present, but ELF namespace and runtime compatibility remain unresolved. The PR explicitly does not claim a physical A315F boot.

These are upstream PR findings, not MIFASK's independent inspection of local DXB1 image bytes. MIFASK now records the evidence boundary and explicitly forbids reusing the cross-variant modules.

## Changes committed

1. Added a `vendor_compatibility` evidence section to `device/a31/target-contract.yml`, recording the reported A315F/A315G identity mismatch, affected partitions, SDK/VNDK gap, VNDK APEX presence and unresolved runtime checks.
2. Extended `tools/validate_a31_contract.py` to fail closed if cross-variant modules are allowed, if upstream reports are misrepresented as local verification, if the SDK/VNDK gap is altered, or if runtime/physical boot is claimed without evidence.
3. Added `tests/test_vendor_compatibility_gate.py` covering those constraints.
4. Integrated the new regression test into `.github/workflows/profile-validation.yml`.
5. Updated `upstream-sources.yml` to current MT6768 main head `7690426b`, with the exact five-commit comparison and PR #13 evidence.

No proprietary image, module, credential or personal data was added.

## Verification boundary

The previous main validation is a confirmed pass. The changes in this report were committed after that run and therefore still require fresh GitHub Actions verification. No new run is described as passed until its job result is inspected.

## ROM status and blockers

- UN1CA A31 target: not verified.
- Historical Android 16 bring-up: upstream-described, not independently reproduced by MIFASK.
- Stock Samsung 4.14.186 source: pinned reference; reproducible build not demonstrated.
- Exact DXB1 AP/Vendor bytes in the MIFASK workspace: absent; upstream artifact hashes do not replace local byte verification.
- Boot/DTB/DTBO/vbmeta/partition map: not independently verified from exact local images.
- Vendor/ODM and proprietary dependency mapping: incomplete.
- SDP/F2FS/inline encryption: static kernel config checks only; runtime data-preservation not tested.
- Full Android 16 device target and ROM build: not ready; no ROM build attempted.
- Physical SM-A315F boot: not tested.

Safe next step: obtain the authorized exact SM-A315F DXB1 AP package and CSC evidence for read-only local inspection. Keep proprietary images and extracted binaries outside the public repository. Do not use the A315G-fingerprinted module set as an A315F donor.

No flashing, partition formatting, bootloader/recovery modification or release publication was performed.
