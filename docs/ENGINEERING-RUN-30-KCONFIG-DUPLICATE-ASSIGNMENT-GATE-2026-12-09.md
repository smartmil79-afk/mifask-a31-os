# Engineering run 30 — fail-closed duplicate Kconfig assignments

Date: 9 December 2026

## Finding

The A31 defconfig auditor parsed assignments into a dictionary and silently retained the last value for each symbol. A contradictory configuration such as:

```text
CONFIG_ALWAYS_PERMISSIVE=y
# CONFIG_ALWAYS_PERMISSIVE is not set
```

could therefore be interpreted solely from whichever assignment appeared last. This weakened the release-security evidence gate.

## Change

- The parser now records every observed assignment and reports any symbol assigned more than once as a BLOCKER, including identical duplicates.
- The auditor continues to report missing required storage/SDP settings and unsafe permissive-mode settings.
- Added regression tests for conflicting duplicate permissive-mode assignments and duplicate required symbols.
- No stock kernel source, defconfig, firmware, or device partition was modified.

Commits:
- `a825239975ebc86ad2670579c4ce0ace292dd36f` — reject duplicate and conflicting A31 Kconfig assignments.
- `bcaf84db8bdb23ca1f53a135712ea51bf6caa8ed` — regression tests.

## Current evidence and limits

The stock Samsung A31 `a31_defconfig` remains a source reference, not a production configuration. The separate SELinux Makefile audit confirms the existence and nesting of a production `CONFIG_ALWAYS_ENFORCE` compiler definition, but explicitly does not prove that a particular Android build invocation supplies all four expected variables or that runtime SELinux is enforcing.

The current ROM readiness report still records:
- no locally acquired DXB1 AP/Vendor bytes;
- no independently verified boot/DTB/DTBO/vbmeta/partition mapping;
- no demonstrated reproducible stock 4.14.186 kernel build;
- no complete Android 16 device target or ROM build;
- no exact-device physical validation.

The upstream porting-kit PR #19 remains an explicitly read-only Linux 6.6 preflight, not a kernel port. PR #12 remains GSI/system-image tooling. PR #13's updated evidence still reports unresolved SDK/VNDK/runtime issues and cross-variant A315G module fingerprints; those modules remain excluded.

## Validation

The new regression cases are committed. Their GitHub Actions execution must complete before this change is considered CI-verified. No kernel or ROM build is claimed.

No flashing, recovery/bootloader modification, partition formatting, or release publication is enabled.
