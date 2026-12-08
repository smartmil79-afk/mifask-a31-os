# A31 kernel device-tree source audit — 8 December 2026

## Scope and immutable source

Repository: https://github.com/Mouhamad10/SM-A315F  
Branch: `A315FXXS5DXB1`  
Reviewed commit: `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`

This is a source-tree inspection only. No kernel compilation, DTB/DTBO extraction, firmware parsing, device read, or boot test was performed.

## Confirmed A31-specific source files

The reviewed commit contains:

- `arch/arm64/configs/a31_defconfig` (blob `9849f31fc26d57dd1ecb7fd448ad83d182d6a98b`): generated Linux/arm64 4.14.186 configuration.
- `arch/arm64/boot/dts/samsung/a31/mt6768-a31_common.dtsi` (blob `9d705e5f54b8e23bdadcf34b45ffe742ec67b691`).
- `arch/arm64/boot/dts/samsung/a31/a31_cis_ser_w00_r00.dts` (blob `9427042cf866edcc17b09325170962c40661e6eb`).
- `arch/arm64/boot/dts/samsung/a31/mt6768-a31_pm_common.dtsi` (blob `24eb0272ebaed9b5e8eae8cc20462fe933d8dfa7`).

This establishes that the pinned kernel source contains A31-specific defconfig and Samsung A31 device-tree source. It does not establish that the sources build or match the user's installed board revision/CSC.

## Findings in the common A31 DTSI

The common DTSI adds an Android firmware node with a vbmeta parts string containing:

`vbmeta,boot,system,vendor,product,odm,prism,optics,vbmeta_samsung,recovery,dtbo,lk,tee1`

It also declares an Android fstab node with `status = "disabled"`.

Engineering implications:

1. The vbmeta parts string is a source-level declaration of components known to this device tree. It is **not** a verified physical partition table, AVB chain, slot map, or installer write map.
2. The disabled fstab node means this DTSI alone cannot be used as the active mount configuration. The actual ramdisk/vendor fstab sources and init flow must be located in the exact stock AP/Vendor images.
3. The explicit `dtbo` and multiple Samsung boot-chain components reinforce that boot image, DT table, DTBO and AVB handling must be audited together. Do not infer a safe image replacement or partition size from this string.
4. The power-management DTSI contains A31-specific PMIC and regulator declarations. These are hardware-sensitive and must not be copied from the A41 tree or edited without board-level evidence.

## UN1CA target cross-check

The reviewed UN1CA `sixteen` tree contains targets:
`a52q, a52sxq, a53x, a71, a72q, a73xq, b0q, g0q, m52xq, o1s, p3s, r0q, r8q, r9s, t2s`.

There is no `target/a31` directory. The A31 kernel DTS source does not fill that missing ROM build-system integration.

## Next evidence required

- Acquire the authorized exact SM-A315F AP and Vendor images into a controlled, read-only workspace and verify their hashes.
- Parse the AP boot image header, embedded DT table, DTB payloads, DTBO image and vbmeta metadata with pinned tools; preserve complete reports and hashes.
- Locate the active fstab files and init mount flow in stock boot/vendor images.
- Reconcile the DTSI vbmeta component names with extracted firmware metadata and actual device partition/slot information. Do not write or resize partitions.
- Review all DTS include dependencies and build targets before attempting the stock 4.14.186 kernel compile.
- Keep Android 16 ROM integration blocked until a complete A31 target adapter, vendor interface strategy, dependency/license inventory and reproducible build recipe exist.

## Safety and result boundary

No proprietary image is included here. No partition write, flash, resize, bootloader change, or recovery modification was performed. No compiled DTB/DTBO, kernel image, ROM image, or successful boot is claimed.
