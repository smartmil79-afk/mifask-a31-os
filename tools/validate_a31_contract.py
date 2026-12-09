#!/usr/bin/env python3
"""Fail-closed consistency checks for MIFASK's A31 target and release gates.

This validates metadata only. It does not prove firmware bytes, partition layout,
kernel compilation, runtime encryption, or device bootability.
"""
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)
    print("PASS: " + message)

profile = load("device/device-profile.yml")
spec = load("device/a31-target-spec.yml")
contract = load("device/a31/target-contract.yml")
sources = load("upstream-sources.yml")

for obj, label in ((profile, "device profile"), (spec, "A31 target spec")):
    dev = obj["device"]
    require(dev["model"] == "SM-A315F", f"{label} identifies SM-A315F")
    require(dev["codename"] == "a31", f"{label} identifies codename a31")

require(profile["device"]["soc"] == "MediaTek MT6768", "profile SoC is MT6768")
require(spec["device"]["soc"] == "MT6768", "target spec SoC is MT6768")
require(spec["rom_target"]["android_version"] == 16, "target Android version is 16")
require(spec["rom_target"]["upstream_a31_target_present"] is False,
        "UN1CA A31 target is not falsely marked present")
require(spec["rom_target"]["integration_status"] != "ready",
        "ROM integration is not marked ready without target evidence")

vendor = contract["evidence"]["vendor_baseline"]
require(vendor["build"] == "A315FXXS5DXB1", "Vendor baseline build matches A315FXXS5DXB1")
require(vendor["image_in_mifask_workspace"] is False,
        "proprietary Vendor image is not claimed to be in the workspace")
require(vendor["status"] == "upstream-artifact-provenance-verified-local-byte-reverification-pending",
        "Vendor provenance and local byte verification remain distinct")
require(len(vendor["extracted_vendor_sha256"]) == 64,
        "extracted Vendor SHA-256 has 64 hex characters")
require(all(c in "0123456789abcdef" for c in vendor["extracted_vendor_sha256"]),
        "extracted Vendor SHA-256 is lowercase hexadecimal")

layout = contract["evidence"]["partition_layout"]
require(layout["exact_device_map_verified"] is False,
        "partition map is not claimed verified on-device")
require(layout["partition_sizes_and_offsets_verified"] is False,
        "partition sizes and offsets are not claimed verified")
require(layout["slot_and_avb_chain_verified"] is False,
        "slot and AVB chain are not claimed verified")

crypto = contract["evidence"]["storage_and_crypto"]
require(crypto["inline_crypt_required"] is True, "inline encryption remains required")
require(crypto["samsung_sdp_required"] is True, "Samsung SDP remains required")
require(crypto["independently_tested_by_mifask"] is False,
        "runtime encryption/SDP is not falsely claimed tested")

safety = contract["safety_gates"]
for key in ("proprietary_firmware_committed", "automated_device_write_operations",
            "automated_partition_formatting", "automated_bootloader_changes",
            "flashable_package_enabled", "rom_build_enabled",
            "physical_device_boot_verified"):
    require(safety[key] is False, f"safety gate {key} remains closed")

policy = sources["automation_policy"]
for key in ("automatic_device_writes", "automatic_partition_formatting",
            "automatic_flashing", "automatic_release_publication"):
    require(policy[key] is False, f"automation policy {key} remains disabled")

print("PASS: A31 contract is internally consistent; metadata checks only.")

historical = next((s for s in sources["sources"] if s["name"] == "Historical Galaxy A31 LineageOS device tree"), None)
require(historical is not None, "historical A31 tree is explicitly pinned as reference-only")
require(historical["reviewed_commit"] == "d6b9aefcc5799a78c5f25704663eb48fbb80411a",
        "historical A31 tree pin matches the inspected immutable commit")
require(historical["status"] == "android-13-reference-proprietary-blob-baseline-mismatch",
        "historical tree is not misrepresented as a DXB1 proprietary source")
require("A315FXXU1DVG8" in historical["notes"] and "A315FXXS5DXB1" in historical["notes"],
        "different proprietary and MIFASK firmware baselines remain explicitly distinguished")

vendor_compat = contract["evidence"]["vendor_compatibility"]
require(vendor_compat["cross_variant_module_reuse_allowed"] is False,
        "A315G-fingerprinted vendor_dlkm/odm_dlkm modules are explicitly excluded")
require(vendor_compat["evidence_status"] == "upstream-report-not-locally-byte-verified",
        "cross-variant module finding is not misrepresented as local image verification")
require(vendor_compat["image_label_reported"] == "SM-A315F"
        and vendor_compat["module_fingerprint_reported"] == "SM-A315G",
        "reported image label and module fingerprint remain distinct")
require(vendor_compat["system_sdk_reported"] == 37
        and vendor_compat["vendor_vndk_reported"] == 31
        and vendor_compat["sdk_vndk_gap"] == 6,
        "System SDK 37 versus Vendor VNDK 31 gap is recorded accurately")
require(vendor_compat["matching_vndk_apex_reported_present"] is True,
        "matching VNDK 31 APEX presence is recorded as reported evidence")
require(vendor_compat["elf_namespace_runtime_compatibility_verified"] is False,
        "VNDK APEX presence is not treated as runtime ELF compatibility proof")
require(vendor_compat["physical_device_boot_verified"] is False,
        "upstream GSI/vendor evidence is not misrepresented as physical boot")
