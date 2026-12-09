# ROM integration readiness — revised 2026-12-09

## Decision: credible upstream A31 Android 16 bring-up exists; MIFASK reproduction is not yet established

The MT6768 A31 porting-kit README explicitly reports historical One UI 8 / Android 16 bring-up on SM-A315F using the stock Android 12 vendor baseline A315FXXS5DXB1. It states that the kernel adapts to the stock vendor's 4.14 ABI and that the vendor partition is not patched. This is meaningful device-specific upstream evidence. The previous description of the upstream project as only a generic porting research kit was incomplete and is superseded by this assessment.

The same repository separately contains GSI normalization/packaging workflows. Those consume an operator-supplied system image and are not the same as the reported One UI 8 bring-up, nor do they create a complete MIFASK ROM. MIFASK has not independently reproduced the One UI bring-up from an immutable, complete source/manifest/toolchain recipe, inspected the exact AP bytes, verified all dependency licenses, or established a controlled physical validation record.

## Verified and reported device integration facts

The upstream `docs/01-device-facts.md` reports:
- SM-A315F, MT6768, 4 GB RAM, eMMC.
- MT6358 main PMIC and S2MU106 charger/fuel-gauge/MUIC/PDIC.
- Imagis IST4050 touchscreen, Samsung smcdsd EA8076-class AMOLED command-mode panel, Mali-G52 MC2, Trustonic TEE 410, SMA1303 amplifier and A31 camera sensors.
- Bootloader baseline A315FXXS5DXB1; Android boot header v2, 2048-byte page size.
- Android DT table in boot (magic `0xd7b7ab1e`) with one entry; separate dtbo partition. Upstream says its rebuilt A31 DTB can be byte-identical to stock with 229 symbols so stock DTBO applies. MIFASK has not checked local DXB1 bytes.
- /data F2FS with inlinecrypt and AES-256-XTS/AES-256-CTS v1 file encryption; Samsung SDP /keydata and /keyrefuge. Kernel needs inline encryption, legacy MMC crypto, SDP and fscrypt SDP.
- Partition names include boot, recovery, dtbo, vbmeta, vbmeta_samsung, super, userdata, metadata, keydata/keyrefuge and modem/NV partitions. This is documentation evidence, not local partition-table measurement.
- Ten vendor modules are reported built for 4.14 and not loadable on a newer kernel without integration. Vendor init scripts must not be modified or modules replaced without exact evidence and a reviewed non-destructive overlay design.

The upstream README identifies Atrocious V6 on Samsung stock 4.14.186 as the daily-driver kernel. Its experimental 4.19.325 port is based on a separate Xiaomi fire tree and patch stack; do not transplant it into the stock 4.14.186 baseline.

## Kernel and security baseline

Pinned Samsung `a31_defconfig` is statically audited for SDP, fscrypt SDP, legacy MMC crypto, F2FS encryption and inline encryption. The same stock config contains `CONFIG_ALWAYS_PERMISSIVE=y` and `CONFIG_SECURITY_SELINUX_DEVELOP=y`, so it is not approved as a production security baseline. Generic `CONFIG_TEE=y` is not proof of Trustonic TEE 410 runtime compatibility. Static config presence does not prove encrypted-data or SDP preservation.

## Vendor provenance

Historical LineageOS A31 proprietary-files metadata identifies A315FXXU1DVG8, not the recorded A315FXXS5DXB1 baseline. Do not reuse that list as a DXB1 extraction recipe. A separate upstream PR reports A315G fingerprints in vendor_dlkm/odm_dlkm under an A315F-labelled image; those modules are rejected as cross-variant donors.

## Build and release gates

1. Obtain lawful exact DXB1 AP package and CSC evidence; inspect locally without flashing.
2. Reproduce the reported upstream One UI 8 bring-up using immutable source SHAs, exact manifests, patches, toolchain digest, dependencies and deterministic build instructions.
3. Verify boot header, kernel/ramdisk, DTB, DTBO, vbmeta/AVB, super and partition metadata from actual AP bytes.
4. Reconcile DXB1 Vendor/ODM blobs and licenses; never commit proprietary binaries.
5. Preserve F2FS, fscrypt, inline encryption and Samsung SDP; establish Trustonic service-chain compatibility and safe data-preservation evidence.
6. Resolve production SELinux configuration and prove enforcing mode.
7. Run reproducible build and record complete logs and artifact hashes.
8. Physically validate the exact SM-A315F before any bootability or release claim.

## Current status

- Upstream historical A31 Android 16 / One UI 8 bring-up: maintainer-reported on stock DXB1 vendor.
- MIFASK independent end-to-end reproduction: not done.
- Exact complete immutable ROM build recipe: not verified.
- Exact DXB1 AP/Vendor bytes locally inspected: no.
- Reproducible stock kernel build: not demonstrated.
- MIFASK Android 16 ROM build: not run.
- ROM artifact produced: no.
- Physical SM-A315F boot and hardware validation: not performed.

Safe next action: obtain the authorized exact DXB1 AP package and CSC/build evidence for read-only local inspection. Keep proprietary images outside the public repository. No flashing, partition formatting, bootloader/recovery modification or release publication is enabled.


## Immutable upstream device-facts provenance (2026-12-09)

MIFASK now pins the exact upstream `docs/01-device-facts.md` Git blob (`872fb43f416dfe81a9d9768d851c378c73cfbd19`) at the reviewed MT6768 kit commit `769aea445c5653e62e76b90d3153b6b1b1159a2a`. CI fetches only this bounded documentation file, computes its Git blob object SHA-1, and checks required device/boot/DTBO/encryption markers. This establishes documentation provenance only; it does not inspect DXB1 AP bytes, prove partition geometry, validate runtime encryption/SDP, or establish a bootable ROM. See [Engineering Run 36](ENGINEERING-RUN-36-IMMUTABLE-UPSTREAM-DEVICE-FACTS-PROVENANCE-2026-12-09.md).

The new verifier was committed, but its Actions execution was not yet visible when Run 36 was recorded. The previous main validation #221 passed before this verifier was added; it must not be cited as validation of the new check.


The first CI execution of the new documentation pin failed because the GitHub web `/raw/` route did not return the exact raw blob bytes. The verifier now uses the canonical `raw.githubusercontent.com` endpoint and has a known Git-object hash unit test. The correction is committed; post-correction CI has not yet been observed. See [Engineering Run 36](ENGINEERING-RUN-36-IMMUTABLE-UPSTREAM-DEVICE-FACTS-PROVENANCE-2026-12-09.md).


## Fresh CI and upstream-head snapshot — 2026-12-09 20:12 UTC

The immutable device-facts verifier correction is now confirmed by GitHub Actions. Push commit `5a20d119a8cf4a53c69c9c93c24d7aa6dcfb8573` completed both relevant workflows successfully:

- Main validation run #234 (`48394504997`): all eight job steps completed successfully, including immutable device-facts provenance, target/firmware contracts, Kconfig/SELinux source audits, and SDP/storage checks. This is static validation only; it produced no build artifact.
- Source readiness run #53 (`48394505024`): all seven job steps completed successfully. Its 36 regression tests passed; immutable A31 evidence and historical tree checks passed; observed UN1CA, MT6768 kit, historical tree and Samsung kernel heads all matched their reviewed pins. The report artifact was uploaded as `a31-rom-source-readiness`, artifact ID `16329074292`, SHA-256 `cf8b1fd26f1e7f7edf1355204abbc71c0e46db5995edd8d81d3d40c0681505b9`.

Observed heads: UN1CA `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; MT6768 kit `769aea445c5653e62e76b90d3153b6b1b1159a2a`; historical Android 13 A31 tree `d6b9aefcc5799a78c5f25704663eb48fbb80411a`; Samsung stock kernel `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. All four matched the reviewed manifest pins.

Important negative result: UN1CA branch `sixteen` still has no `target/a31` files. The workflow correctly kept ROM build eligibility CLOSED. This does not negate the separate maintainer-reported One UI 8 bring-up in the immutable MT6768 A31 evidence snapshot. The historical LineageOS tree remains Android 13 reference material only. The source-readiness artifact is a report, not a ROM or kernel artifact.

The stock defconfig audit still reports `CONFIG_ALWAYS_PERMISSIVE=y` as a release blocker. Static SDP/F2FS configuration checks do not prove runtime Trustonic, encryption or key handling. Exact DXB1 AP/CSC bytes remain unavailable for local read-only verification. No ROM build, kernel compilation, or physical boot was performed.
