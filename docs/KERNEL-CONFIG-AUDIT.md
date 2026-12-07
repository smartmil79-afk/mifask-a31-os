# A31 kernel configuration audit

The workflow `A31 stock-kernel crypto configuration audit` fetches the A31
`a31_defconfig` from the exact reviewed MT6768 porting-kit commit and checks
that the configuration declares the prerequisites for the documented stock
Android 12 data path.

Required declarations:
- ARM64
- F2FS
- inline file encryption
- legacy MMC crypto
- Samsung SDP
- fscrypt SDP integration

The audit is deliberately static. A passing result means only that the source
defconfig contains the expected declarations. It does **not** mean the kernel
compiles, that the symbols are selected in a final generated configuration,
that encryption works at runtime, or that the phone boots.

The workflow does not fetch firmware, build images, write to devices, or
publish releases. Do not use its result as authorization to flash or modify
partitions. Exact stock firmware, vendor ABI, partition metadata, DT/DTBO,
installer behavior and physical-device validation remain separate gates.
