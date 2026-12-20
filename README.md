# Enterprise Cloud Security Architecture

I developed this reference architecture around a fundamental security engineering question: how can infrastructure security requirements be expressed as controls that can be independently tested?

The design separates preventive controls, audit telemetry and detection logic. Azure and AWS implementations remain independent so that their trust boundaries and operational responsibilities are explicit.

## Architecture

```mermaid
flowchart TD
 A[AWS protected storage] --> B[AWS control plane]
 C[Azure protected storage] --> D[Azure control plane]
 B --> E[CloudTrail audit bucket]
 D --> F[Log Analytics workspace]
 E -. candidate detection .-> G[Sigma]
 F -. candidate detection .-> H[KQL]
 G -. analyst review .-> I[Incident response]
 H -. analyst review .-> I
 J[Terraform plan JSON] --> K[Offline policy checks]
```

The diagram represents management-plane telemetry, not storage data-plane logging. Detection and response paths are proposed operational integrations, not deployed services.

## Engineering components

- AWS: S3 public access blocking, encryption, versioning and multi-region management-event CloudTrail.
- Azure: restricted storage configuration, subscription activity export and Log Analytics.
- Python: selected Terraform plan invariants and offline detection predicates.
- Detection candidates: Sigma for CloudTrail changes and KQL for Azure diagnostic setting changes.
- [Threat model](docs/threat-model.md), [telemetry design](docs/telemetry.md), [incident response](docs/incident-response.md) and [security guidance](SECURITY.md).

## Validate locally

Requires Terraform 1.6 or later and Python 3.12 (CI target). No cloud credentials are required for these commands.

```bash
terraform -chdir=terraform/aws init -backend=false
terraform -chdir=terraform/aws validate
terraform -chdir=terraform/azure init -backend=false
terraform -chdir=terraform/azure validate
python3 -m unittest discover -s tests -v
```

To inspect a separately generated Terraform plan JSON:

```bash
python3 policy/check_plan.py private-data/plan.json
```

The checker returns a non-zero exit status for detected violations. Plan JSON can contain sensitive data; never commit it. The checker evaluates selected properties of resources present in the plan; it does not establish that required resources exist, verify all relationships or certify compliance. Unknown security-critical values require review.

## Limitations

No cloud infrastructure has been deployed. Terraform validation checks configuration and provider schemas, not live permissions or delivery. Python tests exercise reference predicates rather than executing KQL or Sigma against a SIEM. No alert routing, automatic containment, organisation-wide logging or Azure private endpoint is implemented. Azure storage data-plane access requires additional private connectivity and identity configuration. Audit storage is versioned but not immutable.

Cloud deployment may incur charges and requires an environment-specific review. All examples are independent reference configurations.

## Licence

MIT.
