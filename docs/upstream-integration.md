# Android 16 / One UI 8 upstream integration assessment

Assessment date: 2026-11-29.

## Selected ROM base

- Project: UN1CA, a work-in-progress Samsung custom-firmware build system.
- Canonical repository: https://github.com/salvogiangri/UN1CA
- A31 port author's fork: https://github.com/Mouhamad10/UN1CA
- Branch: `sixteen`
- Reviewed branch commit: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`
- License declared by upstream README: GPL-3.0 for the project; external dependencies may have separate licenses.

The UN1CA README says its build system downloads/extracts firmware components, applies patches and generates a flashable ZIP. This does not mean every device is supported by the source branch. Device-specific configuration, firmware inputs, build instructions and licensing must be reviewed before enabling an A31 build.

## Device-target audit: important blocker

The recursive source trees for both `salvogiangri/UN1CA` and `Mouhamad10/UN1CA` on branch `sixteen` were inspected. The A31 author's fork contains the same observed target layout as the canonical tree: target configurations are present for devices such as `a52q` and `a52sxq`, but there is no `target/a31`, `target/a315f` or MT6768 platform configuration.

The A31 porting kit documents an Android 16 / One UI 8 port that its maintainer has brought up, but that evidence does not mean an A31 target configuration is included in the general UN1CA build tree. Therefore MIFASK cannot safely select an existing UN1CA target and start a standard build. A dedicated A31 target integration layer is still missing and must be designed against the actual A31 firmware, partition layout, installer assumptions and device patches.

## A31-specific evidence from the porting kit

Reviewed source: https://github.com/Mouhamad10/mt6768-a31-porting-kit
Reviewed main commit: `c328a413eb3548697ad992b91e7b446630c0c7f5`.

The kit README explicitly describes its work as bringing up the A31 on a One UI 8 / Android 16 port with the stock Android 12 vendor `A315FXXS5DXB1`. It says the guiding approach is to adapt the kernel to the stock vendor ABI and not patch the vendor partition.

The kit's kernel notes identify:
- Atrocious V6, Linux 4.14.186, as the working daily-driver reference.
- A separate 4.19 port based on Xiaomi `fire` 4.19.325-cip, with a documented thermal sysrst cooler crash after about one second.
- Critical preservation requirements for F2FS, inline encryption, Samsung SDP and the stock vendor ABI.

The device-facts page describes /data as F2FS with inlinecrypt and Samsung file-encryption parameters, and identifies Samsung SDP partitions /keydata and /keyrefuge. These are release-blocking compatibility requirements.

The porting kit's build-environment notes say the 4.19 kernel compiles but crashes shortly after boot due to the thermal sysrst cooler path. That is not evidence of a stable daily-use kernel. The kit identifies the 4.14.186 kernel as the working reference.

## MIFASK integration decision

1. Treat UN1CA `sixteen` as the ROM build-system upstream, not as a ready-made MIFASK image.
2. Treat the A31 porting kit as the device-specific engineering reference, not as a drop-in UN1CA target.
3. Do not claim that UN1CA currently contains an A31 target; the inspected target tree does not show one.
4. Keep the current stock Android 12 vendor baseline until exact firmware and partition evidence proves a safe alternative.
5. Use the known-working 4.14.186 A31 kernel as the initial compatibility reference. Do not select the experimental 4.19 port for a daily-use release while its documented thermal crash remains unresolved.
6. Do not copy upstream proprietary firmware or distribute a prebuilt ROM without checking applicable licenses and redistribution permissions.
7. Before any full build, design and review a dedicated A31 target adapter, installer/partition mapping, firmware extraction path, device overlays and dependency/license inventory.

## What has not been done

- No UN1CA source has been imported or modified in this repository.
- No A31 target configuration has been implemented in this repository.
- No proprietary Samsung firmware has been downloaded or committed.
- No Android 16 system image or flashable ZIP has been built.
- No Android 16 boot on the user's physical phone has been tested.
- No modem, camera, fingerprint, encryption or thermal test has been performed by MIFASK.

## Next engineering gate

Create a MIFASK-owned A31 target specification and a non-flashing validation pipeline. The specification must be checked against the porting kit's documented A31 facts and the selected stock firmware baseline. Only after target configuration, installer assumptions, firmware extraction and licensing are reviewed should a full build be enabled. Do not package or flash an image merely because the generic UN1CA build scripts run.
