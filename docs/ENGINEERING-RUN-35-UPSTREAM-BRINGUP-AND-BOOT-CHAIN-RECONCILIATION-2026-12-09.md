# Engineering run 35 — upstream bring-up claim and boot-chain evidence reconciliation

Date: 2026-12-09

## Important correction

A fresh direct read of the upstream MT6768 A31 porting-kit README and `docs/01-device-facts.md` shows that the maintainer explicitly reports historical One UI 8 / Android 16 bring-up on the Galaxy A31 SM-A315F using the stock Android 12 vendor baseline A315FXXS5DXB1. The README says the kernel adapts to the stock vendor's 4.14 ABI and vendor is not patched. This is meaningful device-specific evidence and is stronger than the previous characterization of the upstream project as only a porting research kit.

This does **not** prove that MIFASK has independently reproduced that build, that the exact source manifest and toolchain are immutable, that all proprietary dependencies have acceptable licenses, or that a particular resulting image was physically validated. The upstream README separately describes GSI Port Engine workflows; those remain system-image-only and must not be mistaken for the reported One UI bring-up or a complete MIFASK ROM.

## New upstream device facts reviewed

From `docs/01-device-facts.md` on upstream main:

- Bootloader baseline is reported as A315FXXS5DXB1; Android boot header v2, 2048-byte page size.
- Boot contains an Android DT table (magic `0xd7b7ab1e`) with one entry; board overlay is in separate `dtbo` partition.
- The maintainer reports a rebuilt A31 `mt6768.dts` can be byte-identical to stock DTB (229 symbols), allowing stock DTBO application. This is a preservation requirement, not independently checked by MIFASK against local firmware bytes.
- /data is reported as F2FS with inlinecrypt and AES-256-XTS/AES-256-CTS v1 file encryption; Samsung SDP uses /keydata and /keyrefuge. Required kernel options include inline encryption, legacy MMC crypto, SDP and fscrypt SDP.
- The hardware inventory identifies MT6358 plus S2MU106, Imagis IST4050 touchscreen, Samsung smcdsd AMOLED panel, Trustonic TEE 410, Mali-G52 MC2, SMA1303 amplifier and multiple camera sensors.
- The documented partition map includes boot, recovery, dtbo, vbmeta, vbmeta_samsung, super, userdata, metadata, keydata/keyrefuge and modem/NV-related partitions. These are upstream documentation facts, not independently acquired GPT/PMT or AP-image measurements.
- The README lists the Atrocious V6 daily-driver kernel as Samsung stock 4.14.186. Its 4.19.325 experimental port uses a separate Xiaomi fire base and a 29-patch stack; it must not be substituted for the stock 4.14.186 baseline.
- Ten vendor kernel modules are reported as 4.14-built and not loadable on a newer kernel without corresponding integration. Do not remove vendor init lines or replace modules without matching exact build evidence and a reviewed overlay design.

## MIFASK changes

- Updated `upstream-sources.yml` to record the upstream One UI 8 bring-up claim accurately and distinguish it from the separate GSI tooling and MIFASK's uncompleted independent reproduction.
- Rewrote `docs/ROM-INTEGRATION-READINESS.md` to remove the misleading claim that upstream target-layer bring-up is wholly absent. The current blocker is now correctly described as independent reproducibility, source/dependency/license audit, local firmware verification and hardware validation.
- Added this engineering report and indexed it in README.

## Validation evidence

MIFASK main validation run 48370091712 completed successfully. Its seven steps all passed: profile/source pins, A31 target and firmware contract, defconfig/SELinux auditor tests, storage/SDP defconfig audit and SELinux production-enforcement source audit. The run produced no artifacts and was not a kernel or ROM build.

## Remaining blockers

1. Obtain exact authorized SM-A315F DXB1 AP package and CSC evidence for read-only local inspection. No AP bytes are present in the repository evidence.
2. Reproduce the upstream One UI 8 build from a fully pinned source/manifest/toolchain recipe, including all patch stacks and external dependencies.
3. Verify per-file licenses and proprietary blob redistribution constraints.
4. Independently inspect boot header, DTB, DTBO, vbmeta, super/partition metadata and vendor/ODM bytes.
5. Prove runtime Trustonic/SDP, F2FS/fscrypt/inlinecrypt and data-preservation behavior without risking existing userdata.
6. Resolve production SELinux configuration and test enforcing behavior.
7. Validate telephony, Wi-Fi, Bluetooth, cameras, fingerprint, display, charging, thermal and suspend on the exact SM-A315F.

No ROM or kernel build was run. No artifacts were produced. No proprietary binaries were committed. Flashing, partition formatting, bootloader/recovery modification and release publication remain disabled.
