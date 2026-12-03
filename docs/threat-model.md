# Threat model

## Assets and boundaries

Protected workload data, audit records, deployment identities and configuration state are distinct assets. Cloud control planes, workload networks, audit storage and CI runners are separate trust boundaries. Administrative access is assumed to be governed externally; the reference does not implement enterprise identity federation.

| ID | STRIDE category | Threat | Control | Verification |
|---|---|---|---|---|
| T01 | Information disclosure | Anonymous access to object storage | Block public access | Configuration policy |
| T02 | Tampering | Unauthorised modification of audit configuration | Monitor control-plane changes | Detection fixture |
| T03 | Repudiation | Missing management event records | Configure audit export | Terraform validation and eventual live test |
| T04 | Spoofing | Stolen deployment credentials | Short-lived credentials and least privilege | External identity review |
| T05 | Denial of service | Exhausted logging capacity or delivery failure | Monitor delivery and retention | Operational review |
| T06 | Elevation of privilege | Overly broad administrative grants | Review privileged changes | External identity review |

Residual risks include compromised administrators, deletion of audit data by authorised principals, and incomplete telemetry. Storage encryption alone does not establish immutability. No claim of complete STRIDE coverage is made.
