# Upstream A31 kernel build failure triage — 8 December 2026

## Evidence

The MT6768 porting-kit workflow `Build MT6768 kernel -> flashable ZIP` ran against upstream commit `7de4b276072cc44261bd154a9daf788084013523`:

- Run: https://github.com/Mouhamad10/mt6768-a31-porting-kit/actions/runs/47909900448
- Job: `build`, job ID `146944215440`
- Result: failed during `Build Image.gz`

The decoded job log contains these compiler errors:

1. `drivers/misc/mediatek/eccci/hif/ccci_hif_dpmaif.c` lines 472 and 485: pointer-to-integer cast of different size, promoted to error by `-Werror=pointer-to-int-cast`.
2. `drivers/sensorhub/comm/shub_iio.c` line 110: `struct iio_dev` has no member named `driver_module`.

The build also logged missing external Android framework/perflog inputs (including `olog.proto`, `aprotoc`, `olog.pb.h`, and `perflog.h`). These may be optional/generated inputs or workflow environment omissions; the captured compiler failures above are independently sufficient to fail the kernel build.

## Interpretation

- This is a real failed kernel compilation attempt, not a successful image build.
- The run was on the current porting-kit branch head, which includes an A41-focused workflow patch delta. Do not attribute every failure to A31 without checking the exact source/configuration and build invocation.
- The porting-kit kernel workflow is not yet a reproducible A31 release recipe. Its output naming a flashable ZIP does not establish a complete Android ROM.
- No kernel image, flashable ZIP, or ROM from this run is considered a valid release artifact.

## Safe next investigation

1. Reproduce from the immutable A31 kernel branch `Mouhamad10/SM-A315F:A315FXXS5DXB1` and its `a31_defconfig`, not the kit's A41-default workflow.
2. Record the exact compiler/toolchain commit and flags, generated configuration, patch list, and source hashes.
3. Inspect the DPMAIF pointer casts and the target kernel's IIO API declaration before proposing any source fix; do not apply a blind cast or struct-member substitution.
4. Determine whether the Android framework/perflog inputs are required, generated from a matching Android source checkout, or should be explicitly disabled for a kernel-only build.
5. Run the kernel build as a separate engineering milestone. Keep Android ROM integration blocked until the complete A31 userspace target, firmware mapping, dependencies, licensing and boot/DTBO/AVB plan are verified.

## Safety boundary

No upstream source was modified by MIFASK. No binary from this failed run is promoted. No flashing, partition modification, or device test was performed.
