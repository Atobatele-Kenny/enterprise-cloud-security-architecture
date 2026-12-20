"""Offline reference predicates corresponding to candidate detection rules."""

def aws_audit_change(event):
    return (event.get("eventSource") == "cloudtrail.amazonaws.com"
            and event.get("eventName") in {"StopLogging", "DeleteTrail", "UpdateTrail", "PutEventSelectors"}
            and "errorCode" not in event)

def azure_audit_change(event):
    return (str(event.get("OperationNameValue", "")).lower() in {
        "microsoft.insights/diagnosticsettings/delete",
        "microsoft.insights/diagnosticsettings/write"}
        and str(event.get("ActivityStatusValue", "")).lower() in {"success", "succeeded"})
