#!/usr/bin/env python3
"""Fail-closed checks for pinned A31 bring-up documentation and stock defconfig."""
from __future__ import annotations
import argparse
from pathlib import Path

REQUIRED_README = (
    "Galaxy A31 (SM-A315F)", "One UI 8 (Android 16)", "A315FXXS5DXB1", "stock vendor",
)
REQUIRED_FACTS = (
    "Android boot header **v2**", "page size 2048", "Android DT table",
    "`dtbo` partition", "`inlinecrypt`",
    "fileencryption=aes-256-xts:aes-256-cts:v1", "`/keydata`", "`/keyrefuge`", "vendor",
)
REQUIRED_KERNEL_CONFIG = (
    "CONFIG_MMC_CRYPTO_LEGACY=y", "CONFIG_FSCRYPT_SDP=y", "CONFIG_SDP=y",
    "CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y", "CONFIG_BLK_INLINE_ENCRYPTION=y",
    "CONFIG_F2FS_FS_ENCRYPTION=y",
)

def missing(text: str, required: tuple[str, ...]) -> list[str]:
    return [item for item in required if item not in text]

def audit(readme: str, facts: str, kernel_config: str) -> list[str]:
    problems = []
    problems.extend("README missing: " + x for x in missing(readme, REQUIRED_README))
    problems.extend("device facts missing: " + x for x in missing(facts, REQUIRED_FACTS))
    problems.extend("stock a31_defconfig missing: " + x for x in missing(kernel_config, REQUIRED_KERNEL_CONFIG))
    return problems

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--readme", required=True)
    p.add_argument("--device-facts", required=True)
    p.add_argument("--kernel-config", required=True)
    a = p.parse_args()
    problems = audit(Path(a.readme).read_text(), Path(a.device_facts).read_text(), Path(a.kernel_config).read_text())
    if problems:
        raise SystemExit("A31 bring-up evidence audit FAILED:\\n- " + "\\n- ".join(problems))
    print("PASS: pinned A31 documentation and stock a31_defconfig contain required device, boot and encryption evidence.")
    print("NOTE: static source checks do not prove a reproducible build, runtime SDP/key handling, or physical boot.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
