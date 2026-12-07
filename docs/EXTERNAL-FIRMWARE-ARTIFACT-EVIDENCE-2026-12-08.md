# External stock firmware artifact evidence — 8 December 2026

## Finding

The earlier MIFASK firmware audit and target contract incorrectly described the exact SM-A315F stock Vendor provenance as wholly unavailable. The upstream A31 porting-kit Actions run below completed its firmware discovery and Vendor extraction. This establishes externally hosted artifact provenance and hashes; it does **not** mean the proprietary files have been downloaded into the MIFASK workspace or independently parsed here.

## Upstream evidence

- Repository: https://github.com/Mouhamad10/mt6768-a31-porting-kit
- Workflow run: https://github.com/Mouhamad10/mt6768-a31-porting-kit/actions/runs/47381622264
- Firmware discovery artifact: ID `15864461393`, name `a315f-fus-firmware-discovery`, 3,382,775 bytes; expiry 2026-12-18 17:01:30 UTC.
- Stock Vendor artifact: ID `15864216682`, name `a31-a315f-stock-vendor`, 372,808,973 bytes; expiry 2027-03-04 16:56:59 UTC.
- Both artifacts were listed as unexpired in the 2026-12-08 00:45 WAT review. Artifact availability and expiry must be checked again before attempting retrieval.

## Reported firmware identity and hashes

The discovery report was downloaded and inspected during the upstream audit. It records:

| Field | Report value |
|---|---|
| Model / variant | SM-A315F / A315F |
| Region | ILP |
| Firmware | A315FXXS5DXB1 |
| CSC | A315FOJM5DXB1 |
| Firmware ZIP SHA-256 | `b607f00476451603ed4d761788e2de86c9c4ea264e9e111170b4b049955d2591` |
| AP package SHA-256 | `d5df32f1a536e8cc6f525c4c2d74dab41ceee09216ae5a01012bd1e649305774` |
| Extracted Vendor | ext4, 793,567,232 bytes |
| Extracted Vendor SHA-256 | `c0d3aabef74ae2d0562e172e721dbe7961a3227804b38bee81d3d931d20060e6` |
| Sparse super input SHA-256 | `5d041ddb7313b76b4efd7c80642ed6a188f4ab4e2ae2c4359c04128b0017a68f` |

The report states that firmware discovery did not use an IMEI or serial number and did not flash a device.

## Logical partition metadata in the report

| Logical partition | Reported size (bytes) |
|---|---:|
| system | 4,282,175,488 |
| vendor | 793,567,232 |
| product | 1,120,759,808 |
| odm | 4,349,952 |

The report gives a main logical partition group maximum of 6,790,578,176 bytes and 589,725,696 bytes remaining. These are values from the extracted firmware's LP metadata report, not a live-device read. The report does not establish the handset's active slot, exact physical block geometry, AVB chain state, or permission to resize anything.

## Evidence boundaries

- **Verified:** an upstream Actions run completed; its small discovery report was retrieved and inspected; the report contains the firmware identity, hashes, Vendor extraction metadata and LP values above.
- **Externally available at last check:** the separate proprietary Vendor artifact, hosted by upstream Actions.
- **Not done in this MIFASK run:** downloading the 373 MB Vendor artifact into a controlled build workspace, independently re-hashing its bytes, extracting/inspecting the AP archive, or parsing boot/DTB/DTBO/vbmeta images.
- **Not established:** that this is the exact firmware currently installed on the user's handset; live slot/partition geometry; Android 16 runtime compatibility; or physical bootability.

Do not commit either proprietary artifact to this public repository. Use only an authorized, read-only copy in a controlled workspace, verify its SHA-256 against the discovery report, and record tool versions and extraction logs. Never write these images to a device during reconnaissance.

## Build gate

This evidence resolves the **upstream stock Vendor provenance** question, but not the ROM integration gate. The reviewed UN1CA `sixteen` branch still has no `target/a31`. The exact target adapter, complete build manifest, dependency/license inventory, boot/DTBO/AVB mapping and reproducible build recipe remain prerequisites. No ROM build is authorized by this report.
