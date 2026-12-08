#!/usr/bin/env python3
"""Compare observed upstream branch heads with reviewed immutable manifest pins."""
from __future__ import annotations
import argparse, re
from pathlib import Path
SOURCES = {
    "UN1CA Android 16 / One UI 8 build system": "unica_sha",
    "MT6768 Galaxy A31 porting kit": "kit_sha",
    "Historical Galaxy A31 LineageOS device tree": "tree_sha",
    "Samsung Galaxy A31 kernel": "kernel_sha",
}
def reviewed_pins(text: str) -> dict[str, str]:
    found = {}
    for block in re.split(r"(?m)^  - name: ", text)[1:]:
        name = block.splitlines()[0].strip()
        if name not in SOURCES: continue
        match = re.search(r"(?m)^    reviewed_commit: ([0-9a-f]{40})\s*$", block)
        if match: found[name] = match.group(1)
    return found
def validate_observed_sha(value: str, source: str) -> str:
    """Reject abbreviated or malformed observed revisions before comparison."""
    if not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError(f"{source} must be a full 40-character lowercase Git SHA-1")
    return value

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", required=True); p.add_argument("--report", required=True)
    p.add_argument("--unica-sha", required=True); p.add_argument("--kit-sha", required=True); p.add_argument("--tree-sha", required=True); p.add_argument("--kernel-sha", required=True)
    a = p.parse_args(); pins = reviewed_pins(Path(a.manifest).read_text())
    for label, value in (("UN1CA", a.unica_sha), ("MT6768 kit", a.kit_sha), ("A31 tree", a.tree_sha), ("A31 kernel", a.kernel_sha)):
        try:
            validate_observed_sha(value, label)
        except ValueError as exc:
            p.error(str(exc))
    observed = {"UN1CA Android 16 / One UI 8 build system": a.unica_sha, "MT6768 Galaxy A31 porting kit": a.kit_sha, "Historical Galaxy A31 LineageOS device tree": a.tree_sha, "Samsung Galaxy A31 kernel": a.kernel_sha}
    missing = [n for n in SOURCES if n not in pins]
    if missing: raise SystemExit("Missing 40-character reviewed_commit pin(s): " + ", ".join(missing))
    lines = ["", "## Reviewed-pin drift (informational; pins are never rewritten)", "", "| Upstream | Reviewed pin | Observed branch head | Result |", "|---|---|---|---|"]
    for name in SOURCES:
        pin, head = pins[name], observed[name]
        result = "MATCH" if pin == head else "DRIFT — review before adopting"
        lines.append(f"| {name} | {pin} | {head} | **{result}** |")
    lines += ["", "A branch-head change is not automatically accepted as a new build input. Review the diff, device applicability, licensing and dependency provenance, then update the manifest deliberately.", ""]
    with Path(a.report).open("a") as f: f.write("\n".join(lines))
    print("\n".join(lines)); return 0
if __name__ == "__main__": raise SystemExit(main())
