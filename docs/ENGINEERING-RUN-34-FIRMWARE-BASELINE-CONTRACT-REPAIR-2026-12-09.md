# Engineering Run 34 — firmware-baseline contract repair

**Date:** 9 December 2026. **Target:** SM-A315F / MT6768.

## CI failure

MIFASK validation #214 (run `48357826712`, job `148495829663`) failed at the target-contract step. The job log identifies one failed assertion: `different proprietary and MIFASK firmware baselines remain explicitly distinguished`.

The validator correctly requires both complete build identifiers in the historical tree's machine-readable notes: `A315FXXU1DVG8` and `A315FXXS5DXB1`. The previous note mentioned DVG8 and only said “DXB1 baseline”, so the evidence was semantically clear to a reader but incomplete for the exact-string contract. This is a metadata defect, not a firmware compatibility test or a device/build failure.

## Repair

Updated `upstream-sources.yml` to explicitly state that the historical proprietary-files list identifies SM-A315F build `A315FXXU1DVG8`, while MIFASK's recorded stock vendor baseline is `A315FXXS5DXB1`; they are distinct builds and the historical blob list is not a DXB1 extraction recipe. The validator was not weakened and no proprietary files were added.

Commit: `306b7e666ae4d4133c8b4ce7ca4cfd25ee701c52`.

## Upstream review

The MT6768 porting-kit main branch remains at `769aea445c5653e62e76b90d3153b6b1b1159a2a`, eight commits ahead and zero behind immutable A31 evidence `a888e4d0aea9d54e93e79c9132f1461596914f3c`. The two changed paths are the A41-oriented kernel workflow and README. Latest commit is README-only A41 checkpoint documentation.

PR #19 remains open/draft at `7024b17fdee22f0c1129e5dd93e0e259f286eb89`. Its S2MU106 DTBO workflow step still has the previously diagnosed direct-dtc/C-preprocessor include failure. No successful corrected overlay or artifact was established in this run.

## CI evidence

- Failed MIFASK run #214: https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48357826712
- Failed job: `148495829663`.
- Prior MIFASK run #211 (`48345115631`) passed all seven checks but produced no artifacts; those checks are metadata/static-source audits only.
- The corrective commit triggers fresh validation; its result must be checked before calling the repair verified.

## Remaining blockers

- Authorized exact SM-A315F DXB1 AP/CSC package required for private, read-only local byte verification.
- Boot image, DTB/DTBO, AVB, partition geometry and Vendor/ODM dependencies remain unverified from local firmware bytes.
- Reproducible stock 4.14.186 build recipe/toolchain checksums and successful kernel compilation remain unproven.
- Stock defconfig still has `CONFIG_ALWAYS_PERMISSIVE=y`; production SELinux enforcement remains a release blocker.
- SDP, F2FS, fscrypt and inline-encryption evidence is static; runtime keydata/keyrefuge and encrypted userdata preservation remain untested.
- No complete Android 16 target, full ROM build or physical boot is established.

No flashing, partition formatting, bootloader/recovery modification or release publication is enabled.
