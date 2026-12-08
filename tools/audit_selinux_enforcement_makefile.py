#!/usr/bin/env python3
"""Read-only audit of Samsung's production SELinux enforcement Makefile gate.

This verifies that CONFIG_ALWAYS_ENFORCE is defined only under the four
expected production conditions. It does not prove those variables are set
correctly by a particular Android build invocation or that runtime SELinux
is enforcing.
"""
import argparse
from pathlib import Path
import re
import sys

EXPECTED = [
    "ifeq ($(SEC_BUILD_OPTION_VTS),false)",
    "ifeq ($(TARGET_BUILD_VARIANT), user)",
    "ifeq ($(SEC_BUILD_OPTION_PRODUCT_SHIP), true)",
    "ifeq ($(SEC_BUILD_OPTION_SELINUX_ENFORCE),true)",
]
DEFINE = "ccflags-y += -DCONFIG_ALWAYS_ENFORCE=true"


def audit(text):
    stack = []
    findings = []
    definitions = 0
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("ifeq ") or line.startswith("ifneq "):
            stack.append(line)
            continue
        if line == "endif":
            if not stack:
                findings.append(("ERROR", f"unmatched endif at line {number}"))
            else:
                stack.pop()
            continue
        if DEFINE in line:
            definitions += 1
            if stack != EXPECTED:
                findings.append((
                    "BLOCKER",
                    f"line {number}: ALWAYS_ENFORCE definition is not guarded by the exact production conditions; active guards={stack!r}",
                ))
    if stack:
        findings.append(("ERROR", f"unterminated conditional stack: {stack!r}"))
    if definitions == 0:
        findings.append(("BLOCKER", "production ALWAYS_ENFORCE compiler definition not found"))
    if definitions > 1:
        findings.append(("BLOCKER", f"found {definitions} ALWAYS_ENFORCE definitions; expected exactly one"))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("makefile", type=Path)
    args = parser.parse_args()
    findings = audit(args.makefile.read_text(encoding="utf-8", errors="strict"))
    if findings:
        for level, message in findings:
            print(f"{level}: {message}")
        return 1
    print("PASS: exactly one ALWAYS_ENFORCE definition is nested under all four expected production guards.")
    print("LIMIT: build-variable values and runtime SELinux enforcement are not established by this static check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
