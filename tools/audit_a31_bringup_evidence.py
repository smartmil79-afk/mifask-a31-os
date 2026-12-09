#!/usr/bin/env python3
"""Fail-closed checks for the immutable A31 One UI 8 bring-up evidence snapshot."""
from __future__ import annotations
import argparse
from pathlib import Path

REQUIRED_README = (
    "Galaxy A31 (SM-A315F)",
    "One UI 8 (Android 16)",
    "A315FXXS5DXB1",
    "stock vendor",
)
REQUIRED_FACTS = (
    "Android boot header **v2**",
    "page size 2048",
    "Android DT table",
    "`dtbo` partition",
    "`inlinecrypt`",
    "fileencryption=aes-256-xts:aes-256-cts:v1",
    "`/keydata`",
    "`/keyrefuge`",
    "`CONFIG_MMC_CRYPTO_LEGACY`",
    "`CONFIG_FSCRYPT_SDP`",
    "`CONFIG_SDP`",
    "vendor",
)

def missing(text: str, required: tuple[str, ...]) -> list[str]:
    return [item for item in required if item not in text]

def audit(readme: str, facts: str) -> list[str]:
    problems = []
    problems.extend("README missing: " + x for x in missing(readme, REQUIRED_README))
    problems.extend("device facts missing: " + x for x in missing(facts, REQUIRED_FACTS))
    return problems

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--readme", required=True)
    p.add_argument("--device-facts", required=True)
    a = p.parse_args()
    problems = audit(Path(a.readme).read_text(), Path(a.device_facts).read_text())
    if problems:
        raise SystemExit("A31 bring-up evidence audit FAILED:\n- " + "\n- ".join(problems))
    print("PASS: pinned A31 One UI 8 bring-up evidence contains required device, boot and encryption facts.")
    print("NOTE: this validates documentation provenance only; it does not prove a reproducible build or physical boot.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
