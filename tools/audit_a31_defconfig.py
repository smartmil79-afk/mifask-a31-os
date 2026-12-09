#!/usr/bin/env python3
"""Audit an A31 kernel .config without modifying it.

Exit 0 by default so historical upstream configurations can be reported.
Use --enforce to fail when unsafe or required settings are found.
"""
import argparse
from pathlib import Path
import re
import sys

REQUIRED = ("CONFIG_SECURITY_SELINUX", "CONFIG_SDP", "CONFIG_FSCRYPT_SDP",
            "CONFIG_CRYPTO_AES", "CONFIG_CRYPTO_XTS",
            "CONFIG_BLK_INLINE_ENCRYPTION", "CONFIG_MMC_CRYPTO_LEGACY",
            "CONFIG_F2FS_FS", "CONFIG_F2FS_FS_ENCRYPTION")
UNSAFE = ("CONFIG_ALWAYS_PERMISSIVE", "CONFIG_SECURITY_SELINUX_DISABLE")


def parse(text):
    values = {}
    for line in text.splitlines():
        match = re.match(r"^(CONFIG_[A-Za-z0-9_]+)=(.*)$", line.strip())
        if match:
            values[match.group(1)] = match.group(2)
        else:
            match = re.match(r"^# (CONFIG_[A-Za-z0-9_]+) is not set$", line.strip())
            if match:
                values[match.group(1)] = "n"
    return values


def audit(text):
    cfg = parse(text)
    findings = []
    for key in REQUIRED:
        if cfg.get(key) not in ("y", "m"):
            findings.append(("ERROR", f"required setting absent/disabled: {key}"))
    for key in UNSAFE:
        if cfg.get(key) in ("y", "m"):
            findings.append(("BLOCKER", f"unsafe setting enabled: {key}={cfg[key]}"))
    if cfg.get("CONFIG_SECURITY_SELINUX_DEVELOP") == "y":
        findings.append(("REVIEW", "CONFIG_SECURITY_SELINUX_DEVELOP permits permissive mode unless enforcing=1 is supplied; verify the production build-time CONFIG_ALWAYS_ENFORCE path and runtime state"))
    if cfg.get("CONFIG_SECURITY_SELINUX") == "y":
        default = cfg.get("CONFIG_DEFAULT_SECURITY")
        if default != '"selinux"':
            findings.append(("ERROR", "SELinux is enabled but CONFIG_DEFAULT_SECURITY is not explicitly set to selinux"))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--enforce", action="store_true", help="return nonzero for any finding")
    args = parser.parse_args()
    findings = audit(args.config.read_text(encoding="utf-8", errors="strict"))
    if not findings:
        print("PASS: required A31 storage/security settings present; no audited permissive switches enabled.")
        return 0
    for level, message in findings:
        print(f"{level}: {message}")
    print("NOTE: audit is static; it does not prove runtime SELinux, F2FS, inline-crypto, or SDP operation.")
    return 1 if args.enforce else 0


if __name__ == "__main__":
    sys.exit(main())
