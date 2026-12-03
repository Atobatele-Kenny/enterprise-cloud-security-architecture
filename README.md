# Enterprise Cloud Security Architecture

I developed this reference architecture around a fundamental security engineering question: how can infrastructure security requirements be expressed as controls that can be independently tested?

The design separates preventive controls, audit telemetry and detection logic. Azure and AWS implementations remain independent so that their trust boundaries and operational responsibilities are explicit.

## Scope

- Threat modelling and control traceability
- Terraform reference configurations for protected storage and audit telemetry
- Infrastructure policy checks and detection tests

This is an independent engineering reference, not a deployed security platform or a compliance certification. No live cloud resources are required for the initial tests.
