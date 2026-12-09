# Engineering run 37 — provenance CI confirmed and source-readiness reconciliation

Date: 2026-12-09

## Work completed

Re-inspected the MIFASK repository, its latest commits, open issues and pull requests, upstream branch heads, and GitHub Actions jobs/logs/artifacts. MIFASK currently has no open issues or pull requests.

The provenance-verifier correction from Engineering Run 36 is now confirmed by the push-triggered workflows for commit `5a20d119a8cf4a53c69c9c93c24d7aa6dcfb8573`.

### Main validation #234

Run ID: `48394504997`

All eight steps completed successfully:
- device profile and source pins;
- immutable upstream A31 device-facts provenance;
- A31 target and firmware evidence contract;
- defconfig and SELinux regression tests;
- pinned Samsung storage/SDP configuration audit;
- pinned Samsung SELinux production-enforcement source audit.

This is static source validation. No kernel or ROM artifact was produced.

### Source readiness #53

Run ID: `48394505024`

All seven steps completed successfully. All 36 regression tests passed. The workflow fetched and checked out the reviewed source revisions, validated the historical Android 13 A31 tree structure, and verified the immutable A31 One UI 8 bring-up documentation.

Observed branch heads matched the reviewed pins:
- UN1CA `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`
- MT6768 A31 kit `769aea445c5653e62e76b90d3153b6b1b1159a2a`
- Historical A31 Android tree `d6b9aefcc5799a78c5f25704663eb48fbb80411a`
- Samsung stock kernel `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`

The readiness artifact:
- name: `a31-rom-source-readiness`
- artifact ID: `16329074292`
- SHA-256: `cf8b1fd26f1e7f7edf1355204abbc71c0e46db5995edd8d81d3d40c0681505b9`

### Material blockers confirmed

1. UN1CA `sixteen` has no `target/a31` files. Build eligibility correctly remains CLOSED.
2. The separate upstream maintainer-reported A31 One UI 8 bring-up is not an independently reproduced MIFASK build.
3. Stock A31 defconfig still enables `CONFIG_ALWAYS_PERMISSIVE=y`; production SELinux remains a release blocker.
4. Exact DXB1 AP and CSC bytes have not been acquired for local read-only inspection. Boot header, DTB/DTBO, AVB, partition metadata and proprietary dependencies therefore remain unverified from the actual firmware.
5. SDP, F2FS and inline-crypto static configuration checks do not prove runtime Trustonic, encryption or key handling.
6. No reproducible complete kernel recipe, complete Android 16 target manifest, kernel compilation, ROM artifact or physical boot is established.

### Safety and next engineering actions

Keep the ROM build and publication jobs disabled. Do not substitute the Android 13 proprietary-files list for DXB1, do not reuse cross-variant A315G modules, and do not treat a GSI packaging workflow or kernel ZIP as a ROM.

Continue independent source/recipe and licensing reconciliation. The next firmware-dependent task is read-only inspection of the authorized exact SM-A315F DXB1 AP package and CSC/build evidence. No flashing, formatting, bootloader or recovery changes are authorized.

