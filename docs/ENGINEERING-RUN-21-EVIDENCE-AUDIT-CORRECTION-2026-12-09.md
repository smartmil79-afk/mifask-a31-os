# Engineering run 21 — evidence audit correction (2026-12-09)

## Finding

Source-readiness run 24 (48219513151) failed after all 11 regression tests passed. The job log showed the immutable upstream A31 documentation was checked for three kernel Kconfig symbols (`CONFIG_MMC_CRYPTO_LEGACY`, `CONFIG_FSCRYPT_SDP`, `CONFIG_SDP`) that are not stated in the upstream device-facts document. The symbols belong to the stock kernel defconfig, not the device-facts prose. This was a false-negative in MIFASK's audit boundary, not evidence that the kernel lacks those options.

## Independent source verification

Fetched `Mouhamad10/SM-A315F` branch `A315FXXS5DXB1`, file `arch/arm64/configs/a31_defconfig`. The actual pinned file contains:

- `CONFIG_MMC_CRYPTO_LEGACY=y`
- `CONFIG_FSCRYPT_SDP=y`
- `CONFIG_SDP=y`
- `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`

This is static configuration evidence only; it does not prove runtime key handling, Trustonic integration, preservation of encrypted userdata, or device boot.

## Changes committed

- `f6a3a657`: moved Kconfig requirements out of the documentation checklist and into a separate kernel-config input to `audit_a31_bringup_evidence.py`.
- `6bafd19a`: updated regression tests to test missing SDP configuration against kernel config separately from device-facts text.
- `82f18928`: moved the audit invocation until after the pinned stock kernel checkout and supplied the exact `arch/arm64/configs/a31_defconfig` path.

The workflow still checks the pinned A31 bring-up docs for boot header, page size, DT table, DTBO, F2FS encryption and SDP partition facts. It checks Kconfig symbols against the pinned stock defconfig.

## CI evidence

- Main validation run 152 (48219513217) completed successfully; all seven listed steps passed.
- Source-readiness run 24 (48219513151) failed at the evidence audit for the incorrect documentation/Kconfig boundary. Its 11 regression tests passed.
- The correction commits trigger fresh source-readiness and main validation runs. Their final outcomes are not yet confirmed at report creation.
- Source-readiness run 24 produced no artifact because the failing step preceded report upload.

## Other repository review

- MIFASK open issues: none; open PRs: none.
- UN1CA open PRs: none; no verified `target/a31` established by the inspected manifest.
- Historical A31 tree `thirteen`: BoardConfig selects `a31_defconfig` and includes `vendor/samsung/a31/BoardConfigVendor.mk`; this is an Android 13 reference only.
- MT6768 kit still has open draft work including PR #12 (GSI port engine), #13 (Lumi vendor/GSI bridge), #14 (SELinux/kernel compatibility), and #18 (linker audit/provenance). PR #13 explicitly reports A315G fingerprints in vendor_dlkm/odm_dlkm on an A315F-labelled image; reject those modules as an A315F donor. PR #12 describes GSI/system tooling and explicitly disclaims physical boot.
- Samsung kernel branch pin remains `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`; UN1CA `sixteen` pin remains `0c2ea1d61ddc78ae8e6900787f9f9e7269b7b439`; MT6768 kit reviewed main pin remains `7de4b276072cc44261bd154a9daf788084013523`; A31 evidence snapshot remains `a888e4d0aea9d54e93e79c9132f1461596914f3c`.

## Build gate

No full ROM build was started. Exact DXB1 AP/Vendor bytes have not been locally inspected; DVG8 proprietary extraction list remains unreconciled; complete Android 16 device target, firmware mapping, licenses and physical validation are incomplete. No kernel compile, ROM image or physical boot is claimed. Device writes and release publication remain disabled.
