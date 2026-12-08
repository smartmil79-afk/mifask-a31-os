# A31 source licensing and reuse audit — 8 December 2026

## Scope

Read-only inspection of the pinned public source locations used by MIFASK:

- A31 kernel: `Mouhamad10/SM-A315F:A315FXXS5DXB1`
- A31 porting kit: `Mouhamad10/mt6768-a31-porting-kit:7de4b276072cc44261bd154a9daf788084013523`
- UN1CA: `Mouhamad10/UN1CA:sixteen`

This is an engineering provenance review, not legal advice.

## Findings

| Component | Evidence | MIFASK reuse decision |
|---|---|---|
| A31 kernel source | The pinned kernel repository contains `COPYING` with GNU GPL version 2 text; its root Makefile identifies SPDX `GPL-2.0`. | Kernel-derived modifications/distribution must follow the applicable GPL-2.0 obligations and preserve notices/source availability. Audit individual files for additional SPDX identifiers. |
| UN1CA build system | The inspected `sixteen` branch has a root `LICENSE` containing GNU GPL version 3. Its README explicitly warns that external dependencies may use different licenses. | Do not assume every dependency or firmware payload is GPL-3.0. Generate a per-component SBOM/license inventory from the exact build manifest before distribution. |
| A31 porting-kit patches | Its README states kernel patches are GPL-2.0. | Preserve patch provenance and notices; review each patch's origin and SPDX/copyright headers before importing. |
| A31 porting-kit scripts and documentation | The root `LICENSE` path was not found at the reviewed commit. README says scripts and documentation are provided “as-is”, which is not an explicit copyright license grant. | Do not copy or redistribute scripts/documentation into MIFASK based solely on “as-is”. Obtain an explicit license/permission or independently implement behavior from documented facts. |
| Samsung firmware, Vendor, proprietary blobs | Firmware and Vendor are proprietary inputs; successful upstream extraction does not grant redistribution rights. | Keep out of the public repository and public release artifacts unless a separate redistribution authorization is established. Record hashes/provenance only. |

## Build and release requirements

1. Pin every source and binary dependency to an immutable commit, release, or content digest.
2. Collect SPDX identifiers and license texts per source file/package; do not infer a whole repository's license from its root license alone.
3. Preserve GPL notices and provide corresponding source where required for distributed GPL-covered binaries.
4. Record licenses for toolchains, host tools, Android build tools, Python/npm dependencies, and downloaded payloads.
5. Treat Samsung firmware, proprietary Vendor, modem, bootloader and other binary blobs as separate proprietary inputs; never publish them by default.
6. Keep a machine-readable SBOM and a human-reviewed redistribution decision for each release candidate.
7. A clean build or successful boot does not resolve licensing or redistribution questions.

## Evidence links

- [A31 kernel COPYING](https://github.com/Mouhamad10/SM-A315F/blob/A315FXXS5DXB1/COPYING)
- [A31 kernel Makefile](https://github.com/Mouhamad10/SM-A315F/blob/A315FXXS5DXB1/Makefile)
- [UN1CA LICENSE](https://github.com/Mouhamad10/UN1CA/blob/sixteen/LICENSE)
- [A31 porting-kit README](https://github.com/Mouhamad10/mt6768-a31-porting-kit/blob/7de4b276072cc44261bd154a9daf788084013523/README.md)
- [A31 porting-kit root LICENSE lookup](https://github.com/Mouhamad10/mt6768-a31-porting-kit/tree/7de4b276072cc44261bd154a9daf788084013523)

## Gate status

- Kernel GPL-2.0 provenance: **identified; file-level audit still required**.
- UN1CA GPL-3.0 project license: **identified; dependency audit still required**.
- Porting-kit scripts/documentation license: **not established; no copying authorized by this audit**.
- Proprietary firmware redistribution rights: **not established**.
- Complete release SBOM: **not generated**.
- ROM build/release: **remains disabled**.

No source code, firmware, proprietary binaries, secrets, or personal data were copied by this audit.
