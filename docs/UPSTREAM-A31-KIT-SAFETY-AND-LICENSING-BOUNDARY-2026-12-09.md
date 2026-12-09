# Upstream A31 kit safety and licensing boundary audit — 9 December 2026

## Scope and inspected revisions

This review inspected the A31 porting-kit README and device facts at immutable commit `a888e4d0aea9d54e93e79c9132f1461596914f3c`, the Samsung stock kernel `a31_defconfig` on branch `A315FXXS5DXB1`, and MIFASK's current source-readiness workflow and integration policy.

The porting-kit README content was retrieved from the immutable revision. Its reported A31 One UI 8 / Android 16 work is useful upstream engineering evidence, but is not a MIFASK-reproduced ROM build or physical validation result.

## Safety boundary: do not adopt upstream write workflows

The upstream getting-started guide tells users to test kernels by writing them to the recovery partition. The same repository includes a TWRP-flashable ZIP described as disabling a stale vendor fstab entry on an already-flashed /vendor, and a vendor fstab patching script.

These procedures are outside MIFASK's authorized automation boundary. MIFASK automation must not:
- write boot, recovery, vendor, DTBO, vbmeta, or any other device partition;
- install or execute upstream flashable ZIPs;
- run vendor fstab mutation scripts against a device or firmware image;
- change bootloader state, format partitions, or alter encrypted userdata.

The existence of an upstream recovery-based test method does not authorize MIFASK to perform it. Any future hardware validation must be a separately controlled, explicit user-operated process after a complete risk and recovery review. No such step is scheduled or automated.

The porting kit also describes a narrow GSI-specific fstab exception to its general Magisk-overlay model. That exception is not evidence that MIFASK should patch the stock DXB1 Vendor. Preserve the stock Vendor until exact image-level analysis and a reviewed compatibility design justify any proposed change.

## Licensing and redistribution boundary

The README states that kernel patches are GPL-2.0 and that scripts/documentation are provided "as-is", but the inspected repository path does not expose a top-level LICENSE file. That statement alone is not a complete license grant for every script, document, tool, binary, module, or linked artifact.

Consequently:
- do not copy upstream scripts, patches, modules, flashable ZIPs, proprietary blobs, or binary artifacts into MIFASK until the license and provenance of each item are established;
- keep Samsung firmware and proprietary components outside the public MIFASK repository;
- retain source URLs and immutable commit identifiers for review, not as an assumption of redistribution permission;
- perform file-level license review before any code reuse, and record copyright/license notices where required.

The Samsung kernel source remains subject to its applicable GPL obligations. The existence of a public GitHub repository does not waive those obligations or authorize redistribution of Samsung proprietary firmware.

## Device-specific evidence and limits

The pinned device-facts document describes:
- SM-A315F / MT6768 hardware and stock DXB1 vendor;
- Android boot header v2, 2048-byte pages, Android DT table in boot and a separate DTBO partition;
- F2FS, inline encryption, fscrypt and Samsung SDP partitions;
- Trustonic TEE 410;
- stock Vendor kernel modules built for the 4.14 ABI.

These are upstream-documented facts. MIFASK has not inspected the user's original AP package bytes, independently validated partition geometry or AVB metadata, reproduced a complete Android 16 build, or performed physical-device validation. Do not treat the upstream guide's instructions or activity log as MIFASK test results.

The current MIFASK source-readiness workflow checks documentation and pinned stock defconfig. It does not execute the upstream write workflows, and it must remain that way.

## Decision

**Upstream bring-up material: research reference only.** No upstream flash/recovery/vendor-mutation workflow is approved for MIFASK automation. No upstream scripts, patches, binaries, modules or flashable artifacts are imported by this audit.

## Remaining prerequisites

1. Obtain the exact authorized SM-A315F DXB1 AP package and CSC evidence for read-only analysis.
2. Inspect AP boot, DTB/DTBO, vbmeta/AVB and partition metadata without writing to a device.
3. Reconcile Vendor/ODM dependencies and the historical DVG8 extraction list against DXB1.
4. Review exact licenses and provenance for every source and dependency.
5. Establish a reproducible stock 4.14.186 build before designing a full Android 16 build.
6. Require separate exact-device physical validation before any release claim.

No flashing, partition formatting, bootloader or recovery modification, vendor mutation, or release publication is enabled.
