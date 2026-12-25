import unittest
from unittest.mock import Mock

from runtime.android.root_execution import RootOperation
from runtime.android.termux_su_provider import TermuxSuProvider


class TermuxSuProviderErrorPropagationTests(unittest.TestCase):
    def test_missing_executable_path_is_reported_as_not_proven_receipt(self):
        runner = Mock(side_effect=FileNotFoundError("missing su"))
        provider = TermuxSuProvider("device-1", su_path="/nonexistent/su", runner=runner)
        operation = RootOperation(
            operation_id="identity-1",
            principal_id="user-1",
            device_id="device-1",
            provider_id="termux-su",
            capability="android.identity.inspect",
            operation="identity.inspect",
            resource="device:current",
            scope="read:device:identity",
            idempotency_key="identity-1",
            timeout_seconds=3,
        )
        receipt = provider.execute(
            operation, authorization_id="grant-1", timeout_seconds=3
        )
        self.assertIsNone(receipt["returncode"])
        self.assertEqual(receipt["stderr"], "FileNotFoundError")
        self.assertFalse(provider.verify(operation, receipt)["verified"])


if __name__ == "__main__":
    unittest.main()
