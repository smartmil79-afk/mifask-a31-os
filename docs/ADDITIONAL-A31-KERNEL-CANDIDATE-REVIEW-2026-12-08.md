# Additional A31 kernel candidate review — 8 December 2026

## Candidate inspected

Repository: https://github.com/hpbzareth/SM-A315F
File inspected: `README.md`
Fetched Git blob: `a3c65bfc96a7c99fd80a050a6b7bd2e2d65eedce`

The README describes a Samsung Galaxy A31/A41 Linux 4.14.186 kernel called Zareth, based on an Atrocious V6 codebase. It claims Android 16 / One UI 8 use, A31 `a31_defconfig`, Knox SDP/F2FS/inline-crypt support, extensive eBPF backports, and provides AnyKernel3 kernel ZIP releases.

## What this establishes

- A further A31-specific 4.14.186 kernel candidate exists beyond the previously tracked stock-source reference.
- The candidate explicitly lists SM-A315F and `a31_defconfig`.
- Its README describes a kernel-only AnyKernel3 delivery. It is not a complete Android 16 ROM, device tree, vendor package, or build manifest.
- The README's local build snippet concatenates `Image.gz` and a DTB. This is not accepted as a verified SM-A315F boot-image/DT-table recipe; the exact stock boot header, DT table, compression, offsets, page size, DTBO and AVB chain must be inspected before any packaging method is considered.

## Security and compatibility caveats

The README explicitly advertises SELinux permissive mode. MIFASK's target is intended for a stable daily-use Android 16 system; permissive SELinux is not accepted as a release configuration. A claim of successful boot or compatibility in a README is not independent evidence of runtime behavior, vendor-module ABI compatibility, SDP key access, inline encryption, or data preservation.

The README also makes broad claims about eBPF backports and storage decryption. No kernel source diff, complete commit provenance, reproducible CI log, exact firmware pairing, or independent SM-A315F test evidence was established in this read-only review. Those claims remain unverified.

## Decision

Record this repository as an additional research lead only. Do not merge its kernel, use its ZIP, adopt its permissive policy, or infer ROM readiness from its release claims. Before any kernel-source comparison, obtain immutable commit IDs and inspect the full diff against the known stock 4.14.186 baseline, including license notices and every patch's origin. Then validate the exact compiler/toolchain and build output independently.

No binary assets, proprietary firmware, or kernel code were copied. No device operations were performed.
