# Audit telemetry

AWS exports management events through a multi-region account trail to a dedicated encrypted, versioned S3 bucket. Log file validation supports integrity verification but does not prevent deletion. Object-level data events and organisation-wide coverage are outside this baseline.

Azure exports Administrative, Security and Policy subscription activity categories to a Log Analytics workspace with 90-day retention. This does not collect workload, Entra sign-in or storage data-plane events.

The two destinations are independent. No cross-cloud ingestion, alert deployment or SIEM connector is provisioned. The KQL and Sigma files are candidate detection rules requiring backend validation and deployment. Confirm audit delivery, access restrictions, retention and alert routing before operational use. Cloud resources incur charges if applied.
