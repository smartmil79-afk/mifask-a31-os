# Upstream build-pipeline audit — 7 December 2026

## Scope

Read-only review of the A31 kernel repository at `Mouhamad10/SM-A315F:A315FXXS5DXB1`, the A31 porting kit at `Mouhamad10/mt6768-a31-porting-kit:main`, and the MIFASK source-readiness workflow. No source from these repositories was executed and no device image was produced.

## Positive A31 kernel evidence

The Samsung kernel branch contains a real A31-specific source tree, not merely a generic MT6768 reference:

- `arch/arm64/configs/a31_defconfig` (Linux 4.14.186)
- `arch/arm64/boot/dts/mediatek/a31/` and related MT6768 A31 DTS includes
- A31-specific build and preflight workflow definitions
- A31 panel driver sources, including EA8076 support

This is materially stronger evidence for the stock 4.14.186 kernel baseline than the separate 4.19 patch stack. It still does not constitute an Android 16 ROM target.

## Why the upstream workflows are not a reproducible release build

### `a31-build.yml`

This workflow checks out the source and locates likely configs, but its "Build kernel" step deliberately prints that a config must be selected and then exits successfully without invoking `make`. Its green result, if any, is not a kernel build.

### `build-a31-kernel.yml`

This is a separate experimental patch/backport workflow. It:
- downloads a toolchain from a mutable external release URL rather than a content-pinned artifact;
- clones kernel repositories without immutable commit IDs;
- selects patch ranges heuristically from commit messages;
- defaults `skip_failed` to true, allowing patch failures to be skipped;
- combines a 4.14.186 A31 base with a different 4.14 derivative and BPF backports.

It is not an acceptable reproducibility recipe for the conservative stock A31 kernel, and its output must not be treated as a verified Android 16 kernel.

### Repeated BPF queue/stack workflow failures

The latest inspected ten-run window for the Samsung kernel repository showed repeated failures in the experimental BPF 5.4 Queue/Stack Maps workflow. Those runs are not evidence that the stock 4.14.186 baseline cannot build; they concern a separate experimental backport series. They do reinforce the decision not to merge experimental BPF patches into the compatibility baseline without isolated patch and build evidence.

## UN1CA target discrepancy

The A31 porting kit README says its maintainer brought up One UI 8 on the A31 using stock Android 12 vendor firmware and names the UN1CA fork as the ROM source. However, the reviewed UN1CA `sixteen` source tree contains no `target/a31` directory. Therefore the working configuration described by the kit may be maintained outside the reviewed public UN1CA branch, or may involve local changes not represented by that branch. MIFASK must locate and review that exact target source and its manifest before claiming the public UN1CA branch is directly buildable for A31.

## Safe MIFASK decision

1. Keep stock Samsung 4.14.186 A31 sources and `a31_defconfig` as the conservative kernel ABI reference.
2. Do not treat the no-op `a31-build.yml` step as a successful compile.
3. Do not reuse the heuristic OpenELA/BPF workflow as a reproducible A31 release recipe.
4. Keep the 4.19 port and BPF backport experiments isolated from the stock baseline.
5. Do not enable an Android ROM build until the exact A31 One UI 8 target source, manifest, firmware mapping, proprietary dependencies, and license inventory are independently reviewed.

## Evidence still missing

- Exact target-specific UN1CA adapter and its immutable source revision.
- Exact firmware package corresponding to the handset's installed build, with hashes held outside the public repository.
- Parsed boot, DTB, DTBO, vbmeta, super/logical partition metadata and partition sizes.
- Full proprietary blob inventory, extraction instructions and redistribution/licensing decisions.
- Successful, immutable-input kernel and ROM build logs, followed by physical-device validation.

## Current result

A31 kernel source and device-tree foundations exist in the public kernel repository. A complete, reproducible Android 16 ROM target has not been demonstrated. No ROM or kernel image was built by this audit.
