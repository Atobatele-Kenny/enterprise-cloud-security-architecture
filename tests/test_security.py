import unittest
from policy.check_plan import evaluate, REQUIRED
from detections.evaluate import aws_audit_change, azure_audit_change

def plan(kind, values, unknown=None, actions=None):
    return {"resource_changes": [{"mode": "managed", "type": kind, "address": "example.resource", "change": {"actions": actions or ["create"], "after": values, "after_unknown": unknown or {}}}]}

class PolicyTests(unittest.TestCase):
    def test_secure(self):
        for kind, values in REQUIRED.items():
            self.assertEqual(evaluate(plan(kind, values)), [])

    def test_public_storage(self):
        kind = "azurerm_storage_account"
        values = dict(REQUIRED[kind], public_network_access_enabled=True)
        self.assertEqual(len(evaluate(plan(kind, values))), 1)

    def test_unknown(self):
        kind = "aws_cloudtrail"
        self.assertTrue(evaluate(plan(kind, REQUIRED[kind], {"enable_logging": True})))

    def test_delete(self):
        self.assertTrue(evaluate(plan("aws_cloudtrail", None, actions=["delete"])))

    def test_invalid_plan(self):
        with self.assertRaises(ValueError):
            evaluate({})

class DetectionTests(unittest.TestCase):
    def test_aws_positive(self):
        self.assertTrue(aws_audit_change({"eventSource": "cloudtrail.amazonaws.com", "eventName": "StopLogging"}))

    def test_aws_failed(self):
        self.assertFalse(aws_audit_change({"eventSource": "cloudtrail.amazonaws.com", "eventName": "StopLogging", "errorCode": "AccessDenied"}))

    def test_aws_unrelated(self):
        self.assertFalse(aws_audit_change({"eventSource": "s3.amazonaws.com", "eventName": "GetObject"}))

    def test_azure_positive(self):
        self.assertTrue(azure_audit_change({"OperationNameValue": "Microsoft.Insights/diagnosticSettings/delete", "ActivityStatusValue": "Succeeded"}))

    def test_azure_failed(self):
        self.assertFalse(azure_audit_change({"OperationNameValue": "Microsoft.Insights/diagnosticSettings/delete", "ActivityStatusValue": "Failed"}))
