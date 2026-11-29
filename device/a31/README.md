# MIFASK Galaxy A31 target adapter scaffold

Status: **NOT BUILD-READY**. This directory records the integration contract only. It is not an installer, recovery package, firmware extractor, or flashable image.

## Why this is a scaffold

UN1CA discovers supported devices by enumerating directories under `target/` and expects a complete target-specific configuration. The inspected `sixteen` branch has no `a31` target. Creating an empty directory with a guessed config would make the target appear selectable without making it safe or functional.

The A31 porting kit documents a separate One UI 8 bring-up against stock Android 12 vendor firmware. MIFASK must adapt and validate that work rather than assume the generic UN1CA device layout applies.

## Machine-checked target contract

[`target-contract.yml`](target-contract.yml) is the machine-readable source of the A31 integration contract. It separates source-documented facts from values that still require verification against the exact authorized firmware installed on the device. In particular, the boot header/page size and DTB/DTBO relationship are not treated as independently verified MIFASK facts.

The profile-validation workflow checks that the A31 target remains disabled until firmware identity, partition metadata, installer writes, encryption/SDP, licensing, reproducibility, hardware validation and recovery planning have evidence. Passing this workflow validates the contract metadata only; it does not compile a kernel or ROM.

## Target contract

| Area | Current evidence | MIFASK state |
|---|---|---|
| Product identity | Samsung SM-A315F, codename a31 | Source documented |
| SoC | MediaTek MT6768 | Source documented |
| Vendor baseline | A315FXXS5DXB1, Android 12 | User/project baseline; image not acquired |
| Kernel ABI reference | Samsung 4.14.186; Atrocious V6 reported working | Reference only; not integrated |
| Experimental kernel | 4.19 port reports thermal sysrst crash | Blocked |
| Boot image | Android boot header v2; 2048-byte page size documented by kit | Must verify against authorized stock image |
| Device tree | Stock DTB/DTBO relationship documented by kit | Must verify from exact firmware |
| Data | F2FS, inlinecrypt, Samsung SDP | Must preserve; not tested by MIFASK |
| Installer partition map | A31 partition names documented by kit | Not implemented |
| Firmware assertions | Must be based on exact installed bootloader/firmware evidence | Not implemented |
| Firmware extraction | Must use user-authorized firmware and respect component licenses | Not implemented |
| OTA/update path | No A31-compatible implementation established | Not implemented |

## Non-negotiable engineering gates

1. Obtain and identify the exact, user-authorized stock firmware package and record cryptographic hashes. Do not commit proprietary firmware images.
2. Independently inspect its partition metadata, boot image header, DTB/DTBO and vendor version. Do not infer partition sizes or firmware assertions from another model.
3. Audit the A31 porting kit's installer, recovery fstab, scripts and patch licensing before adapting any component.
4. Keep stock vendor untouched until compatibility is demonstrated.
5. Preserve F2FS, inline encryption, Samsung SDP and the `keydata` / `keyrefuge` requirements.
6. Keep the known-working 4.14.186 kernel as the ABI reference; do not promote the experimental 4.19 kernel while the thermal crash remains.
7. Build and test in CI without device-write operations. No automated flashing, partition formatting, bootloader changes or destructive commands.
8. Require physical-device validation and a documented recovery/backup plan before any release candidate.

## Exit criteria

This scaffold can be promoted to a real UN1CA target only when every target-specific configuration value is backed by the exact A31 firmware or source evidence, the installer is audited, and a reproducible build completes. A successful source/metadata CI run does not satisfy those criteria.


## Firmware and partition phase

See [`docs/firmware-partition-audit.md`](../../docs/firmware-partition-audit.md) for the pinned reference-source partition inventory, installer audit, evidence gaps, and promotion gates. The listed partition names are not an exact-device map; no partition-writing or flashing implementation is enabled.
