# Compatibility and release gates

A successful source build is not proof of device compatibility.

## Gate 0 — Source and licensing audit
- Pin every upstream repository to an immutable commit.
- Review device support declarations and applicable licenses.
- Record firmware provenance without committing proprietary firmware or secrets.

## Gate 1 — Device baseline
- Confirm exact model and region/CSC.
- Record stock partition map, boot image format, vendor fingerprint and security patch.
- Establish a verified stock recovery path and backup plan.

## Gate 2 — Static compatibility
- Review device tree, kernel ABI, vendor modules and HAL interfaces.
- Verify F2FS, inline crypto, fscrypt and Samsung SDP requirements.
- Review SELinux policy, AVB/vbmeta expectations and dynamic partition layout.
- Do not infer compatibility from matching baseband strings alone.

## Gate 3 — Build validation
- Reproducible source checkout and pinned dependencies.
- Build logs, toolchain versions, commit IDs and artifact SHA-256.
- Validate package structure and target-device assertions.
- No release artifact if a required check fails.

## Gate 4 — Hardware validation
Required evidence on the exact SM-A315F:
- boot and reboot stability
- encrypted user-data access
- calls, SMS and mobile data
- Wi-Fi, Bluetooth and GPS
- front/rear cameras and flash
- fingerprint, audio, sensors and USB
- charging, battery reporting and thermal behaviour
- suspend/resume and extended idle stability

## Release rule
Do not call a build a daily-driver release until all critical functions pass repeated testing. A kernel-only package is not a complete ROM.
