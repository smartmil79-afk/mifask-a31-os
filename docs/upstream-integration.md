# Android 16 / One UI 8 upstream integration assessment

Assessment date: 2026-11-29.

## Selected ROM base

- Project: UN1CA, a work-in-progress Samsung custom-firmware build system.
- Canonical repository: https://github.com/salvogiangri/UN1CA
- Branch: `sixteen`
- Reviewed branch commit: `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`
- License declared by upstream README: GPL-3.0 for the project; external dependencies may have separate licenses.

The UN1CA README says its build system downloads/extracts firmware components, applies patches and generates a flashable ZIP. This does not mean every device is supported by the source branch. Device-specific configuration, firmware inputs, build instructions and licensing must be reviewed before enabling an A31 build.

## A31-specific evidence from the porting kit

Reviewed source: https://github.com/Mouhamad10/mt6768-a31-porting-kit
Reviewed main commit: `c328a413eb3548697ad992b91e7b446630c0c7f5`.

The kit README explicitly describes its work as bringing up the A31 on a One UI 8 / Android 16 port with the stock Android 12 vendor `A315FXXS5DXB1`. It says the guiding approach is to adapt the kernel to the stock vendor ABI and not patch the vendor partition.

The kit's kernel notes identify:
- Atrocious V6, Linux 4.14.186, as the working daily-driver reference.
- A separate 4.19 port based on Xiaomi `fire` 4.19.325-cip, with a documented thermal sysrst cooler crash after about one second.
- Critical preservation requirements for F2FS, inline encryption, Samsung SDP and the stock vendor ABI.

The device-facts page describes /data as F2FS with inlinecrypt and Samsung file-encryption parameters, and identifies Samsung SDP partitions /keydata and /keyrefuge. These are release-blocking compatibility requirements.

## MIFASK integration decision

1. Treat UN1CA `sixteen` as the ROM build-system upstream, not as a ready-made MIFASK image.
2. Treat the A31 porting kit as the device-specific engineering reference.
3. Keep the current stock Android 12 vendor baseline until exact firmware and partition evidence proves a safe alternative.
4. Use the known-working 4.14.186 A31 kernel as the initial compatibility reference. Do not select the experimental 4.19 port for a daily-use release while its documented thermal crash remains unresolved.
5. Do not copy upstream proprietary firmware or distribute a prebuilt ROM without checking applicable licenses and redistribution permissions.
6. Before any full build, inspect UN1CA device support/configuration, build scripts, required firmware sources, extraction requirements, host resource needs and supported output packaging.

## What has not been done

- No UN1CA source has been imported or modified in this repository.
- No proprietary Samsung firmware has been downloaded or committed.
- No Android 16 system image or flashable ZIP has been built.
- No Android 16 boot on the user's physical phone has been tested.
- No modem, camera, fingerprint, encryption or thermal test has been performed by MIFASK.

## Next engineering gate

Perform a read-only source/configuration audit of the UN1CA branch and the A31 kit's build workflow, then create a reproducible, non-flashing CI job that validates source pins and device prerequisites. A full ROM build should only be enabled after the device-specific build path and licensing are confirmed.
