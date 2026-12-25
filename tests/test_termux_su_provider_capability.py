import unittest
from dataclasses import replace
from unittest.mock import patch

from runtime.android.root_execution import RootExecutionOperation, RootExecutionRejected
from runtime.android.termux_su_provider import TermuxSuProvider


def identity_operation():
    return RootExecutionOperation(
        operation_id="identity-1",
        principal_id="user-1",
        device_id="device-1",
        provider_id="termux-su",
        capability="android.identity.inspect",
        operation="identity.inspect",
        resource="device:current",
        scope="read:device:identity",
        idempotency_key="identity-1",
        timeout_seconds=5,
    )


class TermuxSuProviderCapabilityTests(unittest.TestCase):
    def test_missing_su_path_disables_all_capabilities(self):
        with patch("runtime.android.termux_su_provider.shutil.which", return_value=None):
            provider = TermuxSuProvider("device-1")
        self.assertFalse(provider.discover()["available"])
        self.assertFalse(any(provider.capabilities().values()))
        with self.assertRaises(RootExecutionRejected):
            provider.execute(identity_operation(), authorization_id="grant-1", timeout_seconds=3)

    def test_nonroot_selinux_output_cannot_verify_root_execution(self):
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su")
        operation = replace(
            identity_operation(),
            capability="android.selinux.get",
            operation="selinux.get",
        )
        receipt = {
            "provider_id": "termux-su",
            "device_id": "device-1",
            "operation_id": operation.operation_id,
            "returncode": 0,
            "stdout": "2000\nEnforcing\n",
            "timed_out": False,
        }
        self.assertFalse(provider.verify(operation, receipt)["verified"])


if __name__ == "__main__":
    unittest.main()
