# Engineering Run 33 — upstream A31 DTBO preflight failure analysis

**Review date:** 9 December 2026  
**Target:** Samsung Galaxy A31 SM-A315F / MT6768  
**Scope:** Inspect MIFASK latest commits and Actions, upstream MT6768 PR #19, and the exact failed job log. No firmware or device writes.

## New upstream evidence

MT6768 porting-kit PR #19 head:
`7024b17fdee22f0c1129e5dd93e0e259f286eb89`

GitHub Actions run `48323323738`, job `148371526591`, completed with failure. Its source inventory, unit tests, source materialization, native eBPF contract, board-DTS reference audit, DTB gate and minimal DTBO seed compile all passed. The next step, **Compile A31 S2MU106 MFD DTBO**, failed:

```
kernel/a31-6.6/dts/a31-s2mu106-mfd.dts:7.1-9 syntax error
FATAL ERROR: Unable to parse input tree
```

The inspected DTS contains:

```dts
#include <dt-bindings/pinctrl/mt6768-pinfunc.h>
```

The workflow invokes `dtc -@ -I dts -O dtb` directly on that source. The C-preprocessor directive is not expanded by dtc; this is the concrete cause of the parser failure. Subsequent S2MU106 staging, donor inventory and fuel-gauge audit steps were skipped, and artifact upload was skipped. No S2MU106 overlay artifact was produced.

A likely safe upstream correction is to preprocess the DTS with a pinned/known cpp implementation and explicit kernel include paths/flags, then feed the preprocessed DTS to dtc. The result should be decompiled and checked for the expected overlay fragments and symbols. This has **not** been applied or validated in the upstream repository by MIFASK; the upstream maintainer owns that code.

## MIFASK work completed

Updated `upstream-sources.yml` to record:
- Exact PR #19 head, failed run and job IDs.
- The failed step and direct-DTC/include root cause.
- Passed versus skipped steps and absence of uploaded artifact.
- The distinction between a minimal DTBO seed success and the failed S2MU106 overlay.
- Current upstream open PR inventory: #19, #18, #17, #14, #13, #12, #7 and #2.

Manifest update commit: `66d5790e0db285a8a49434d25dd03563d38cc377`.

## MIFASK CI evidence

Latest MIFASK validation run #211 (`48345115631`) completed successfully. Its single job passed all seven steps:
1. Device identity and source pins.
2. A31 target contract and firmware evidence boundaries.
3. Defconfig, SELinux and upstream readiness regression tests.
4. Pinned Samsung storage/SDP defconfig audit.
5. Pinned Samsung SELinux enforcement source gate.

The run has zero artifacts. This is a metadata/source audit only, not a kernel or ROM build. MIFASK open issues and pull requests are both zero.

## Other current evidence

- MT6768 main: `769aea445c5653e62e76b90d3153b6b1b1159a2a`, 8 ahead / 0 behind immutable A31 evidence; latest head change is README-only A41 checkpoint documentation.
- PR #19 remains draft and read-only; its S2MU106 overlay step currently fails.
- Samsung SM-A315F kernel branch remains at `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`.
- UN1CA `sixteen` remains at `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; no verified A31 target.
- Stock defconfig still contains `CONFIG_ALWAYS_PERMISSIVE=y`; SELinux release approval remains blocked.
- DXB1 AP/CSC image bytes are not available for local verification. Boot/DTB/DTBO/AVB, partition geometry and local Vendor/ODM mapping remain unverified.

## Next steps

1. Keep the stock 4.14.186 path as the priority; do not switch to experimental 6.6 based on a source inventory.
2. Track whether upstream PR #19 corrects cpp preprocessing and reruns the failed overlay step.
3. Do not copy or consume an unbuilt overlay as an A31 hardware driver port. A syntactically compiled DTBO is not proof of pin, IRQ, I2C, PMIC or charger correctness.
4. Obtain authorized exact SM-A315F DXB1 AP/CSC firmware for read-only inspection and local hash verification.
5. Continue separate production SELinux build-variable/effective-config analysis; preserve SDP, fscrypt and encrypted userdata.

No kernel compilation, complete Android 16 ROM, S2MU106 hardware integration or physical boot is claimed. No proprietary firmware was committed. No flashing, partition formatting, bootloader/recovery changes or release publication is enabled.
