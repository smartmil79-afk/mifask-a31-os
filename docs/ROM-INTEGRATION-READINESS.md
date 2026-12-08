# ROM integration readiness — 2026-12-07

## Decision: integration is blocked at the upstream target layer

The A31-specific porting kit is relevant device research, but it is not itself a One UI ROM source tree. Its own getting-started guide describes three manually dispatched workflows: boot-log triage, GSI normalization/packaging, and kernel packaging. The GSI workflow packages an image supplied by the operator; it does not port or prove that the image boots.

The linked UN1CA source is a generic Samsung One UI build system. Its README describes a firmware base derived from Galaxy S22. The public UN1CA supported-device page currently lists Galaxy A52, A52s, A54, A71, A72, A73, M52 and S21 FE variants; SM-A315F is not listed. UN1CA's FAQ says devices not listed are unsupported.

The MIFASK review queried the linked fork's sixteen branch for expected target/a31 configuration entry points (target.sh, config.sh, device.mk, README.md, and build.prop); each returned not found. This is not an exhaustive tree proof, but it provides no evidence of an A31 target configuration. The source must not be treated as an A31-ready build.

## Relevant A31 technical baseline

The porting kit documents:
- Android 12 stock vendor baseline: A315FXXS5DXB1.
- Stock kernel: Samsung 4.14.186.
- A31 boot image header v2 and DT table / DTBO relationship.
- F2FS, inline encryption, fscrypt and Samsung SDP keydata/keyrefuge requirements.
- A 4.19.325 experimental kernel that reportedly boots briefly and then crashes in the thermal sysrst cooler; it is not a release candidate.
- A 4.14.186 community kernel described by the kit as its working daily-driver reference. MIFASK has not independently reproduced those claims.

These upstream details are leads and must be checked against exact device images and logs. Do not infer compatibility from a successful compile.

## Work completed in MIFASK

- Confirmed the device profile and recorded the stock baseline supplied by the user.
- Pinned upstream repositories and commits in upstream-sources.yml.
- Reviewed the A31 kit's own build workflow descriptions and hardware compatibility notes.
- Confirmed the generic UN1CA branch does not currently expose the expected A31 target configuration files.
- Added an automated source-readiness gate so future changes can detect when an A31 target directory appears.

## Work required before an Android 16 ROM build

1. Obtain a lawful, exact SM-A315F stock firmware baseline for the user's CSC and record hashes/partition metadata locally. Proprietary images must not be committed to the public repository.
2. Complete a file-level review of the UN1CA source branch and determine whether a separate, maintained A31 target configuration exists outside the generic fork.
3. If no maintained target exists, implement the A31 target integration from verified device data: firmware source mapping, partition layout, product properties, CSC, kernel/DTB/DTBO assumptions, vendor interfaces, SELinux and required proprietary components.
4. Resolve the Android 16 userspace/vendor compatibility design while preserving encryption and stock vendor behaviour. The porting kit's assertions are not substitutes for testing.
5. Only then add a build workflow that produces a candidate artifact with source provenance, logs and SHA-256. Keep flashing and release publication disabled.
6. Physical validation must be done on the exact SM-A315F before the artifact can be called bootable or daily-driver ready.

## Current status

- A31-specific ROM source tree integrated: no.
- UN1CA A31 target config verified: no.
- Android 16 ROM build executed: no.
- ROM image produced: no.
- Device boot tested: no.
- Safe next action: obtain and review the complete target/source configuration and implement the missing device integration; do not launch a generic UN1CA build.

## Evidence clarification — 9 December 2026

The target contract now records external upstream artifact identifiers and SHA-256 metadata for the reported DXB1 AP/Vendor baseline. This is provenance metadata only: the exact authorized package bytes have not been retrieved into the MIFASK analysis workspace and independently re-hashed there. Do not describe the firmware as locally acquired or image-inspected until that step is completed.

The pinned stock kernel defconfig has also been inspected for F2FS encryption, inline block encryption and Samsung SDP configuration symbols. Those static settings do not prove runtime encryption, SDP key compatibility, SELinux enforcing state, or successful access to existing encrypted userdata.

The latest confirmed MIFASK validation is run 48169303442 (#129), conclusion success. It ran metadata/contract checks, regression tests and the pinned SELinux source audit. It produced no artifacts and was not a kernel or ROM build.

See [Engineering run 16 — firmware provenance and CI evidence reconciliation](ENGINEERING-RUN-16-FIRMWARE-PROVENANCE-RECONCILIATION-2026-12-09.md) for exact source revisions, CI steps and remaining evidence requirements.
