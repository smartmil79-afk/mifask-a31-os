# SELinux development-mode and production-enforcement audit — 8 December 2026

## Source evidence

At the reviewed A31 kernel commit `7094c6dc05cfe30576d0f01bf0109bcc1c369ed5`:

- `security/selinux/Kconfig` defines `CONFIG_SECURITY_SELINUX_DEVELOP` with default `y`. Its help text explicitly says development mode starts permissive unless `enforcing=1` is supplied, and permits runtime toggling through selinuxfs.
- The same Kconfig defines `ALWAYS_ENFORCE` and `ALWAYS_PERMISSIVE` as distinct options. The latter prevents SELinux from entering enforcing mode.
- `security/selinux/Makefile` conditionally adds the C preprocessor define `CONFIG_ALWAYS_ENFORCE=true` only for a narrow production build condition: non-VTS, `TARGET_BUILD_VARIANT=user`, `SEC_BUILD_OPTION_PRODUCT_SHIP=true`, and `SEC_BUILD_OPTION_SELINUX_ENFORCE=true`.
- `security/selinux/hooks.c` uses that preprocessor define to force the enforcing state in relevant paths.

This is more nuanced than inspecting the defconfig alone. The existence of the production Makefile condition does not prove that a future MIFASK build sets all four variables correctly. Nor does it prove runtime policy load and enforcement on the handset.

## Implemented change

The read-only defconfig auditor now emits a review finding when `CONFIG_SECURITY_SELINUX_DEVELOP=y`. The finding requires evidence for the production `CONFIG_ALWAYS_ENFORCE` build path and runtime state. A regression test covers this case.

The strict auditor therefore rejects treating a development-mode config as release-ready merely because SELinux is compiled in and its default policy is named.

## Remaining validation

- Reproduce the actual production build invocation and record the four Make variables.
- Inspect the final compiler command / preprocessed SELinux objects to confirm `CONFIG_ALWAYS_ENFORCE` is defined in the intended build.
- Verify the final kernel command line does not undermine the intended state.
- On the exact SM-A315F, verify SELinux state after boot and after policy load, and test Samsung SDP and encrypted data access.
- Do not remove SDP, encryption hooks, or security components to make enforcement appear to pass.

No kernel source, stock defconfig, firmware, or device data was modified. This is an audit/test improvement only.
