import subprocess
import unittest
from types import SimpleNamespace

from runtime.android.root_execution import (
    AuthorizationGrant,
    GovernedRootExecutor,
    RootExecutionRejected,
    RootOperation,
)
from runtime.android.termux_su_provider import TermuxSuProvider


class FakeAuthorizer:
    def authorize(self, operation):
        return AuthorizationGrant(
            authorization_id="grant-1",
            principal_id="user-1",
            device_id=operation.device_id,
            provider_id=operation.provider_id,
            operation_id=operation.operation_id,
            capability=operation.capability,
            scope=operation.scope,
            issued_at=990.0,
            expires_at=1100.0,
        )


class FakeRunner:
    def __init__(self, results):
        self.results = list(results)
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        value = self.results.pop(0)
        if isinstance(value, Exception):
            raise value
        return value


def result(code=0, stdout="", stderr=""):
    return SimpleNamespace(returncode=code, stdout=stdout, stderr=stderr)


def identity_operation():
    return RootOperation(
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


class TermuxSuProviderTests(unittest.TestCase):
    def test_discovery_fails_closed_when_su_wrapper_has_no_backend(self):
        runner = FakeRunner([result(1, "", "No su program found"), result(1, "", "No su program found")])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        self.assertFalse(provider.discover()["available"])
        self.assertFalse(provider.capabilities()["android.identity.inspect"])

    def test_governed_identity_probe_requires_uid_zero_and_verifies(self):
        runner = FakeRunner([
            result(stdout="0\n"),
            result(stdout="0\n"),
            result(stdout="uid=0(root) gid=0(root)\ncontext=u:r:su:s0\n"),
        ])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        executor = GovernedRootExecutor(provider, FakeAuthorizer(), clock=lambda: 1000.0)
        outcome = executor.execute(identity_operation())
        self.assertTrue(outcome["ok"])
        self.assertEqual(outcome["status"], "VERIFIED_BY_EXECUTION")
        self.assertEqual(len(runner.calls), 3)
        self.assertEqual(runner.calls[-1][0][2], provider._OPERATIONS["identity.inspect"][1])

    def test_unknown_operation_is_rejected_without_shell_interpolation(self):
        runner = FakeRunner([])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        operation = identity_operation()
        operation = RootOperation(
            **{**operation.__dict__, "operation": "shell.exec"}
        )
        with self.assertRaises(RootExecutionRejected):
            provider.execute(operation, authorization_id="grant-1", timeout_seconds=5)
        self.assertEqual(runner.calls, [])

    def test_revoked_grant_cannot_dispatch(self):
        runner = FakeRunner([])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        provider.revoke("grant-1")
        with self.assertRaises(RootExecutionRejected):
            provider.execute(identity_operation(), authorization_id="grant-1", timeout_seconds=5)
        self.assertEqual(runner.calls, [])

    def test_timeout_returns_unverified_receipt(self):
        runner = FakeRunner([subprocess.TimeoutExpired(["su"], 2)])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        receipt = provider.execute(identity_operation(), authorization_id="grant-2", timeout_seconds=2)
        self.assertTrue(receipt["timed_out"])
        self.assertFalse(provider.verify(identity_operation(), receipt)["verified"])


if __name__ == "__main__":
    unittest.main()
