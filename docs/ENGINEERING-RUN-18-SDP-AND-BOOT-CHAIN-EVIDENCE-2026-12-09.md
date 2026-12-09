# Engineering run 18 — SDP and boot-chain evidence reconciliation

Date: 2026-12-09

## Fresh source review

Reviewed the current MIFASK manifest, target contract, profile-validation workflow, defconfig auditor, regression tests, and the pinned Samsung kernel defconfig at:

- Repository: https://github.com/Mouhamad10/SM-A315F
- Branch: `A315FXXS5DXB1`
- Commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`
- File: `arch/arm64/configs/a31_defconfig`

Also reviewed the MT6768 porting-kit `README.md` and `docs/01-device-facts.md` on `main`, including the `a315f-stock-vendor-source` and `a31-forensic-audit-gate` branch copies of the device-facts document.

## Important verified configuration

The pinned Samsung defconfig explicitly contains:

- `CONFIG_MMC_CRYPTO_LEGACY=y`
- `CONFIG_FSCRYPT_SDP=y`
- `CONFIG_SDP=y`
- `CONFIG_BLK_INLINE_ENCRYPTION=y`
- `CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y`
- `CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y`
- `CONFIG_F2FS_FS=y`
- `CONFIG_F2FS_FS_ENCRYPTION=y`
- `CONFIG_TEE=y`

It has `CONFIG_TEEGRIS_TEE_SUPPORT` disabled. The upstream device-facts document identifies the A31 TEE as Trustonic TEE 410 (t-base), so TEEgris must not be treated as a required equivalent. These are source/defconfig facts only; they do not prove runtime Trustonic service operation, SDP key handling, keydata/keyrefuge preservation, or successful mount of existing encrypted userdata.

## Engineering changes

1. `11eb1025` — the read-only A31 defconfig auditor now requires `CONFIG_FSCRYPT_SDP` and `CONFIG_MMC_CRYPTO_LEGACY` in addition to existing F2FS, fscrypt, SDP, AES/XTS and inline block-crypto settings.
2. `66a4ff6f` — regression fixtures now cover both additional prerequisites and verify that absence is reported.
3. `244a3de4` — profile validation workflow now fetches the exact pinned Samsung kernel revision into an isolated checkout and audits its real `a31_defconfig`. The stock permissive-mode finding is reported, not hidden; it remains a separate release blocker.
4. `f5ef1ad6` — isolated the storage-audit checkout from the SELinux source-audit checkout so both steps can coexist in one GitHub Actions job.
5. `84428b27` — reconciled ROM readiness documentation with the newly reviewed upstream device facts and the exact SDP configuration evidence.
6. `1d8294bc` — clarified the README's description of upstream One UI 8 bring-up.

## Upstream One UI 8 evidence: corrected interpretation

The MT6768 porting-kit README maintainer describes historical One UI 8 / Android 16 bring-up on the stock Android 12 A315FXXS5DXB1 vendor. This is meaningful upstream A31 evidence and the previous MIFASK summary understated it.

The reviewed UN1CA `sixteen` branch still has no expected `target/a31` directory, and the public supported-device list does not list SM-A315F. These statements are not contradictory: the porting kit reports a historical bring-up effort, while MIFASK has not independently reproduced a complete, immutable, license-reviewed ROM build recipe from that effort. The porting kit's GSI Port Engine is explicitly system-image-only. Its separate 4.19.325-cip patch stack is based on Xiaomi `fire` and must not be applied to the Samsung 4.14.186 stock baseline.

The porting kit device-facts document reports boot header v2, 2048-byte pages, Android DT table in boot, a separate dtbo partition, and stock DTB/DTBO symbol compatibility. Those are attributed upstream findings; MIFASK has not independently confirmed them from locally acquired DXB1 AP bytes.

## CI evidence and limitations

The latest fully inspected prior MIFASK validation was run #134 (ID `48193198251`) on commit `baca8ef6`. Its job and every listed step completed successfully. It predates the changes in this report. A workflow run associated with the latest README commit `1d8294bcc3d204cd8ec30dcc2886cfe6b3066052` was not returned at inspection time; fresh CI for the new defconfig gate is therefore pending.

No kernel compilation, ROM compilation, image generation, or physical boot is claimed.

## Remaining blockers

- Obtain the authorized exact DXB1 AP package and CSC evidence for read-only local verification.
- Independently inspect boot, DTB/DTBO, vbmeta/AVB, super/LPMeta, fstab and partition geometry.
- Reconcile DVG8 historical proprietary extraction references against exact DXB1 Vendor/ODM contents and licensing.
- Verify the Trustonic TEE and Samsung SDP runtime chain without risking existing encrypted userdata.
- Establish a clean reproducible stock 4.14.186 kernel build using a pinned and hashed toolchain.
- Reproduce and audit the upstream Android 16 / One UI 8 bring-up recipe before designing MIFASK's complete target.
- Require exact SM-A315F physical validation before any release claim.

No proprietary binaries, firmware, secrets or personal data were committed. No flashing, partition formatting, bootloader changes, recovery modification or release publication was performed or enabled.
