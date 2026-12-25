import subprocess
import unittest
from dataclasses import replace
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
    def test_discovery_is_side_effect_free_and_does_not_claim_root(self):
        runner = FakeRunner([])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        discovery = provider.discover()
        self.assertTrue(discovery["available"])
        self.assertTrue(discovery["transport_present"])
        self.assertFalse(discovery["root_backend_verified"])
        self.assertTrue(provider.capabilities()["android.identity.inspect"])
        self.assertEqual(runner.calls, [])

    def test_governed_identity_probe_requires_uid_zero_and_verifies(self):
        runner = FakeRunner([
            result(stdout="0\nuid=0(root) gid=0(root)\ncontext=u:r:su:s0\n"),
        ])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        executor = GovernedRootExecutor(provider, FakeAuthorizer(), clock=lambda: 1000.0)
        outcome = executor.execute(identity_operation())
        self.assertTrue(outcome["ok"])
        self.assertEqual(outcome["status"], "VERIFIED_BY_EXECUTION")
        self.assertEqual(len(runner.calls), 1)
        self.assertEqual(runner.calls[0][0][2], provider._OPERATIONS["identity.inspect"][1])

    def test_present_wrapper_without_root_backend_is_not_proven(self):
        runner = FakeRunner([result(1, "", "No su program found")])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        executor = GovernedRootExecutor(provider, FakeAuthorizer(), clock=lambda: 1000.0)
        outcome = executor.execute(identity_operation())
        self.assertFalse(outcome["ok"])
        self.assertEqual(outcome["status"], "NOT_PROVEN")
        self.assertEqual(len(runner.calls), 1)

    def test_unknown_operation_is_rejected_without_shell_interpolation(self):
        runner = FakeRunner([])
        provider = TermuxSuProvider("device-1", su_path="/termux/bin/su", runner=runner)
        operation = replace(identity_operation(), operation="shell.exec")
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
