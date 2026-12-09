#!/usr/bin/env python3
"""Verify the immutable upstream A31 device-facts document against its Git blob pin."""
from __future__ import annotations
import argparse
import hashlib
import re
from pathlib import Path
from urllib.request import Request, urlopen
import yaml

REQUIRED_MARKERS = (
    "A315FXXS5DXB1",
    "0xd7b7ab1e",
    "`dtbo`",
    "inlinecrypt",
    "FSCRYPT_SDP",
    "S2MU106",
    "Trustonic",
    "keydata",
    "keyrefuge",
)

def git_blob_sha1(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()

def audit_bytes(data: bytes, expected_blob_sha: str) -> list[str]:
    if not re.fullmatch(r"[0-9a-f]{40}", expected_blob_sha):
        return ["expected blob SHA must be a full lowercase 40-character Git SHA-1"]
    actual = git_blob_sha1(data)
    errors = []
    if actual != expected_blob_sha:
        errors.append(f"Git blob SHA mismatch: expected {expected_blob_sha}, got {actual}")
    text = data.decode("utf-8", errors="replace")
    errors.extend(f"required device-facts marker missing: {marker}" for marker in REQUIRED_MARKERS if marker not in text)
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="upstream-sources.yml")
    args = parser.parse_args()
    manifest = yaml.safe_load(Path(args.manifest).read_text(encoding="utf-8"))
    source = next((item for item in manifest["sources"] if item["name"] == "MT6768 Galaxy A31 porting kit"), None)
    if source is None:
        parser.error("MT6768 Galaxy A31 porting kit source entry is missing")
    commit = source["reviewed_commit"]
    path = source.get("device_facts_path", "")
    expected = source.get("device_facts_blob_sha", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        parser.error("reviewed_commit must be a full immutable Git SHA")
    if not path or path.startswith("/") or ".." in Path(path).parts:
        parser.error("device_facts_path must be a safe repository-relative path")
    repository = source["repository"].rstrip("/")
    if not repository.startswith("https://github.com/"):
        parser.error("device-facts source must use the canonical GitHub repository URL")
    raw_repository = repository.replace("https://github.com/", "https://raw.githubusercontent.com/", 1)
    url = f"{raw_repository}/{commit}/{path}"
    request = Request(url, headers={"User-Agent": "MIFASK-A31-evidence-audit/1.0"})
    with urlopen(request, timeout=30) as response:
        data = response.read(2_000_001)
    if len(data) > 2_000_000:
        parser.error("upstream device-facts document exceeds the 2 MB audit limit")
    errors = audit_bytes(data, expected)
    if errors:
        for error in errors:
            print("FAIL: " + error)
        return 1
    print(f"PASS: {path} matches immutable Git blob {expected} at {commit}.")
    print("PASS: boot-table, DTBO, DXB1, S2MU106, Trustonic and encryption markers present.")
    print("NOTE: this verifies documentation provenance only, not firmware bytes or device behavior.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
