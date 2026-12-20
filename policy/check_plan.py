"""Evaluate selected security invariants against Terraform plan JSON."""
import argparse
import json
from pathlib import Path

REQUIRED = {
    "aws_s3_bucket_public_access_block": {"block_public_acls": True, "block_public_policy": True, "ignore_public_acls": True, "restrict_public_buckets": True},
    "azurerm_storage_account": {"public_network_access_enabled": False, "shared_access_key_enabled": False, "allow_nested_items_to_be_public": False, "https_traffic_only_enabled": True, "min_tls_version": "TLS1_2"},
    "aws_cloudtrail": {"enable_logging": True, "enable_log_file_validation": True, "is_multi_region_trail": True},
}

def evaluate(plan):
    violations = []
    changes = plan.get("resource_changes")
    if not isinstance(changes, list):
        raise ValueError("Expected Terraform resource_changes list")
    for resource in changes:
        if resource.get("mode") != "managed":
            continue
        change = resource["change"]
        address = resource["address"]
        if change["actions"] == ["delete"]:
            if resource["type"] in REQUIRED:
                violations.append(f"{address}: deletion requires review")
            continue
        after = change.get("after") or {}
        unknown = change.get("after_unknown") or {}
        for key, expected in REQUIRED.get(resource["type"], {}).items():
            if unknown.get(key) or after.get(key) != expected:
                violations.append(f"{address}: {key} must be {expected}")
    return violations

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("plan")
    args = parser.parse_args()
    violations = evaluate(json.loads(Path(args.plan).read_text()))
    print(json.dumps({"violations": violations}, indent=2))
    return int(bool(violations))

if __name__ == "__main__":
    raise SystemExit(main())
