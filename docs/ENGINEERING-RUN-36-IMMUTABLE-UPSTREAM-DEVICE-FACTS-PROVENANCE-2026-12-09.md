# Engineering run 36 — immutable A31 device-facts provenance gate

Date: 2026-12-09

## Work performed

Inspected the current MIFASK main branch, the MT6768 A31 porting-kit main branch, the immutable A31 evidence revision, the Samsung SM-A315F stock-kernel branch, open upstream work, and the latest MIFASK validation associated with the previous engineering head.

The upstream file `docs/01-device-facts.md` was fetched from `Mouhamad10/mt6768-a31-porting-kit`. GitHub returned blob SHA:

`872fb43f416dfe81a9d9768d851c378c73cfbd19`

The reviewed MT6768 main commit remains:

`769aea445c5653e62e76b90d3153b6b1b1159a2a`

The comparison from immutable A31 evidence commit `a888e4d0aea9d54e93e79c9132f1461596914f3c` remains 8 ahead / 0 behind, with only `.github/workflows/build-kernel.yml` and `README.md` changed. This is not new A31 device integration.

The stock kernel branch `A315FXXS5DXB1` still resolves to `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. Its `a31_defconfig` was fetched directly; it is a Linux 4.14.186 configuration and still contains the documented permissive SELinux setting. No kernel build was attempted.

## Changes committed

- `6710de6d`: added `tools/verify_upstream_device_facts.py`. It fetches only the explicitly pinned documentation path at the immutable reviewed commit, enforces a 2 MB bound, computes the Git blob SHA-1 object identifier, and checks for required A31 boot/DTBO, DXB1, S2MU106, Trustonic, F2FS/inline-crypt and SDP markers. It explicitly says that document verification is not firmware-byte or runtime verification.
- `9e6d9d17`: added unit tests for Git blob hashing, content drift, missing SDP markers and malformed pins.
- `f57654b8`: added the exact upstream documentation path and blob SHA to `upstream-sources.yml`.
- `7c8527ac`: wired the immutable provenance check and regression tests into the main validation workflow.

The new CI run was not yet returned by the commit-to-workflow-run query at the time this report was authored. Therefore the new verifier is committed but its GitHub Actions execution is not claimed as passed.

## Existing CI evidence

The previous MIFASK head `2f20de5940b4b080d4a41a22d038df2e5941c16d` has completed validation run #221 (`48382206153`) with conclusion `success`. That run predates the new provenance verifier and does not validate the changes above.

## Source and safety findings

- Upstream README reports a historical One UI 8 / Android 16 bring-up on the SM-A315F stock DXB1 vendor. This remains maintainer-reported evidence, not an independently reproduced MIFASK build.
- The upstream device-facts document describes Android boot header v2, 2048-byte pages, Android DT table magic `0xd7b7ab1e`, separate `dtbo`, F2FS inline encryption, Samsung SDP, S2MU106 and Trustonic TEE 410. The new check pins this document; it does not verify AP bytes or hardware.
- PR #19 remains an open draft read-only Linux 6.6 preflight. The previously inspected S2MU106 overlay DTS preprocessing failure remains unresolved in the evidence available this run.
- The historical LineageOS proprietary list is for DVG8, not DXB1; it is not used as an extraction recipe.
- Cross-variant A315G vendor_dlkm/odm_dlkm modules remain prohibited as A315F donors.
- UN1CA's branch is not treated as a verified standalone A31 target configuration merely because the porting-kit README reports a One UI 8 bring-up using it.

## Current blockers

1. Authorized exact DXB1 AP firmware and CSC/build evidence are not available in the MIFASK workspace for read-only byte inspection.
2. Exact partition sizes/offsets, logical metadata, AVB chain, boot image, DTB and DTBO remain unverified from local firmware bytes.
3. DXB1 proprietary dependency extraction and per-file license review are incomplete.
4. Production SELinux configuration remains unresolved; stock defconfig has `CONFIG_ALWAYS_PERMISSIVE=y`.
5. No immutable end-to-end ROM manifest/toolchain recipe has been independently reproduced.
6. No MIFASK kernel compilation, complete ROM compilation or physical SM-A315F boot is claimed.

## Safety

No proprietary firmware or personal data was committed. No flashing, partition formatting, bootloader changes, recovery modification or release publication was performed. The new check downloads only a bounded public documentation file from a pinned source revision.


## CI failure found and corrected

Validation run #228 (`48394237801`) executed the new check and failed at the immutable blob comparison. The job log showed that the GitHub web `/raw/` route returned content whose computed object hash was `b4a72bf1f7f96f054dc311a9b4b9445d70210d18`, not the pinned blob `872fb43f416dfe81a9d9768d851c378c73cfbd19`. The device contract and earlier source-pin step passed; later tests were skipped.

The fetch URL was corrected to use the canonical `raw.githubusercontent.com/{owner}/{repo}/{commit}/{path}` endpoint. The Git blob implementation was also checked against the known Git object hash for the bytes `test\\n`, which is `9daeafb9864cf43055ae93beb0afd6c7d144bfa4`.

Correction commit: `fdf05ebfacbd319769a5d98a174b9c0c3f85d40b`.

A post-correction Actions run was not yet returned by the commit-to-run API at the time of this addendum. The new check remains unverified in CI until a run completes successfully.
