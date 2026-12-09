# Engineering Run 29 — stock SELinux defconfig blocker and CI interpretation

**Review date:** 9 December 2026  
**Target:** Samsung Galaxy A31 SM-A315F / MT6768  
**Scope:** Read-only source audit; no kernel or firmware changes.

## Direct source finding

The pinned Samsung kernel source at
`Mouhamad10/SM-A315F@7094c6dc05cfe30576d0f01bf0109bcc1c369ed`
was fetched directly. Its
`arch/arm64/configs/a31_defconfig` contains:

- `CONFIG_SECURITY_SELINUX=y`
- `CONFIG_SECURITY_SELINUX_DEVELOP=y`
- `CONFIG_ALWAYS_PERMISSIVE=y`
- `CONFIG_DEFAULT_SECURITY="selinux"`
- `CONFIG_SDP=y`

The combination is a release blocker. In particular, the explicit
`CONFIG_ALWAYS_PERMISSIVE=y` setting cannot be reconciled with a secure
daily-use release by pointing to SELinux being compiled in or named as the
default security module. The development-mode option also requires proof
of the production enforcement path.

## Auditor and CI interpretation

MIFASK's existing `tools/audit_a31_defconfig.py` already classifies
`CONFIG_ALWAYS_PERMISSIVE=y` as a BLOCKER and
`CONFIG_SECURITY_SELINUX_DEVELOP=y` as REVIEW. Its default invocation is
intentionally non-fatal so evidence collection can complete; only
`--enforce` makes any finding fail the command.

The completed main validation run
[48298545475](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48298545475)
passed all workflow steps, and the source-readiness run
[48298455967](https://github.com/smartmil79-afk/mifask-a31-os/actions/runs/48298455967)
passed all seven steps. Those are metadata, regression and source-audit
successes. They do **not** mean the stock kernel config is release-safe.
The storage/SDP audit artifact and crypto audit also do not establish
runtime SELinux enforcement.

## Safe engineering decision

- Do not edit or overwrite the upstream stock defconfig.
- Do not simply unset the permissive symbols without understanding Samsung
  build scripts, Kconfig dependencies, vendor expectations and the
  `CONFIG_ALWAYS_ENFORCE` production Makefile conditions.
- Before a production kernel build, establish a separate reviewed
  MIFASK configuration/build recipe and prove all required production
  Make variables are supplied.
- Inspect the final generated .config and compiler/preprocessor evidence.
- Require exact SM-A315F boot validation of enforcing SELinux, policy load,
  Samsung SDP and encrypted userdata access.
- Keep firmware extraction read-only and never alter user data.

## Build status

No kernel build or ROM build was run. The complete Android 16 target,
DXB1 AP/CSC image-level verification, Vendor/ODM dependency mapping and
physical-device validation remain outstanding. No flashing, partition
formatting, bootloader or recovery modification, or release publication
is authorized.
