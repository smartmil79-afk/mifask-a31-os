# Engineering run 24 — A31 Linux 6.6 preflight boundary review

Date: 2026-12-09

## Work performed

Reviewed the current MIFASK source manifest and readiness report, the latest Actions run/job/artifact records, the pinned Samsung A31 kernel branch, the MT6768 porting-kit main head, open upstream PR #19 and its complete changed-file list, plus the UN1CA branch head.

Updated `upstream-sources.yml` to pin the exact reviewed PR #19 head and to state the hardware/boot gaps explicitly.

## New upstream evidence

The MT6768 porting kit PR #19 remains an open draft at:

- Branch: `a31-6.6-bringup`
- Reviewed head: `3070cd61e80a8ebd1cfca42ac62313a718263d19`
- Latest commit status endpoint: zero statuses reported at review time.

Its lock file pins four source trees:

| Source | Revision | Intended role |
|---|---|---|
| Android 15 Linux 6.6 | `6b8fa3c7e38bbd7e08a5b8cfa49879c34f10b4b2` | Kernel base |
| Samsung SM-A315F stock | `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5` | A31 DTS and device-specific reference |
| MT6768 kernel modules | `7628b5e9c3356a3cc780ff097bb2cddd5db91307` | Platform module overlay |
| MT6768 connectivity | `f3da62423e7995232d9b07e22f3827829ee94615` | Connac1 WLAN/BT/FM sources |

The PR explicitly says source provenance is stage 0 only. Stages 1–6 remain engineering work. Its own documentation identifies missing A31 board DTS, S2MU106 PMIC/USB/charger, Samsung display panel, touch controller and boot integration. The 6.6 platform module source contains useful MT6768 pieces, but is not a complete A31 board port.

The preflight adds a native Linux 6.6 eBPF config contract and emits a source inventory. Its workflow is read-only and explicitly does not produce a kernel image or flashable artifact. The PR head currently reports no commit status checks. This is not a green build and must not be described as one.

PR #12 remains GSI/system-image tooling and is not a full ROM builder.

## Stock 4.14.186 track

The Samsung `A315FXXS5DXB1` branch head remains `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`. The repository has several kernel workflows, including `.github/workflows/build-a31-kernel.yml`, but their existence is not proof that a clean, unmodified stock 4.14.186 build has completed reproducibly. MIFASK has not run that build. It remains the preferred baseline, separate from experimental 4.19 and 6.6 work.

## MIFASK CI evidence

MIFASK validation run #173 (`48258090397`) completed successfully. All listed steps passed: source pins, target contract, regression tests, pinned Samsung storage/SDP defconfig audit and SELinux source audit. It generated no artifacts. This is static validation only, not a kernel or ROM build.

MIFASK currently has no open issues or pull requests.

## Decisions

- Keep stock Samsung 4.14.186 as the first kernel-build target.
- Track 6.6 as a separate experimental research track; do not substitute it for the stock baseline.
- Do not transplant 4.14 drivers directly into 6.6; port against the newer APIs with source and hardware evidence.
- Do not treat native eBPF config validation as evidence of working SoC drivers, board DTS, storage, charging, display, touch or boot.
- Do not copy proprietary firmware or unreviewed upstream code.
- Do not automate flashing, recovery/bootloader changes, partition formatting or release publication.

## Remaining blockers

1. Exact authorized SM-A315F DXB1 AP firmware bytes and CSC evidence are still not available in the MIFASK workspace for read-only image-level verification.
2. The historical DVG8 proprietary blob manifest is not a DXB1 extraction recipe.
3. No complete A31 Android 16 device target and exact end-to-end build recipe has been independently reproduced.
4. Trustonic TEE 410 and Samsung SDP runtime/data-preservation behavior are not proven by static Kconfig.
5. No reproducible stock 4.14.186 kernel build or physical SM-A315F validation is recorded.

No ROM, kernel image or successful device boot is claimed.
