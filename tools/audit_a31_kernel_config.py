#!/usr/bin/env python3
"""Static audit of the A31 4.14 defconfig's data-compatibility prerequisites.

This checks configuration declarations only. It does not compile a kernel or
prove runtime encryption, vendor ABI compatibility, or device bootability.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

REQUIRED = {
    "CONFIG_ARM64": "arm64 architecture",
    "CONFIG_F2FS_FS": "F2FS filesystem",
    "CONFIG_FS_ENCRYPTION_INLINE_CRYPT": "inline file encryption",
    "CONFIG_MMC_CRYPTO_LEGACY": "legacy MMC crypto support",
    "CONFIG_SDP": "Samsung SDP support",
    "CONFIG_FSCRYPT_SDP": "fscrypt SDP integration",
}
OPTIONAL = {
    "CONFIG_DM_VERITY": "device-mapper verity",
    "CONFIG_EROFS_FS": "EROFS filesystem",
}

def parse_config(path: Path) -> tuple[dict[str, str], int]:
    values: dict[str, str] = {}
    duplicate_declarations = 0
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = re.fullmatch(r"(CONFIG_[A-Z0-9_]+)=(.*)", line)
        if match:
            key, value = match.groups()
            if key in values:
                duplicate_declarations += 1
            # Kconfig-generated files can repeat symbols; use the last declaration.
            values[key] = value
            continue
        unset = re.fullmatch(r"# (CONFIG_[A-Z0-9_]+) is not set", line)
        if unset:
            key = unset.group(1)
            if key in values:
                duplicate_declarations += 1
            values[key] = "n"
    return values, duplicate_declarations

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("config", type=Path)
    parser.add_argument("--json", type=Path, required=True)
    args = parser.parse_args()
    values, duplicate_declarations = parse_config(args.config)
    checks = []
    for group, entries in (("required", REQUIRED), ("optional", OPTIONAL)):
        for symbol, description in entries.items():
            value = values.get(symbol, "missing")
            checks.append({
                "group": group, "symbol": symbol, "description": description,
                "value": value, "passed": value in ("y", "m") if group == "required" else True,
            })
    result = {
        "scope": "static defconfig declaration audit only",
        "config": str(args.config),
        "checks": checks,
        "duplicate_declarations_last_value_used": duplicate_declarations,
        "required_passed": all(x["passed"] for x in checks if x["group"] == "required"),
        "runtime_crypto_verified": False,
        "kernel_compiled": False,
        "device_boot_verified": False,
    }
    args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for item in checks:
        print(f"{'PASS' if item['passed'] else 'FAIL'} {item['symbol']}={item['value']} ({item['description']})")
    print(f"Repeated declarations: {duplicate_declarations} (last value used)")
    print("Scope: static config only; no build, runtime, or device claim.")
    return 0 if result["required_passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
