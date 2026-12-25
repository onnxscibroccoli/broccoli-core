import unittest

from runtime.android.root_execution import (
    AuthorizationGrant, GovernedRootExecutor, RootExecutionRejected, RootOperation,
)


class FakeProvider:
    def __init__(self, verified=True):
        self.calls = 0
        self.verified = verified
        self.revoked = []

    def discover(self):
        return {"provider_id": "ksu", "device_id": "device-1", "available": True}

    def capabilities(self):
        return {"module.inspect": True}

    def execute(self, operation, *, authorization_id, timeout_seconds):
        self.calls += 1
        return {"receipt_id": "receipt-1", "authorization_id": authorization_id}

    def verify(self, operation, receipt):
        return {"verified": self.verified}

    def revoke(self, authorization_id):
        self.revoked.append(authorization_id)


class FakeAuthorizer:
    def __init__(self, grant=None):
        self.grant = grant

    def authorize(self, operation):
        return self.grant


def operation():
    return RootOperation(
        operation_id="op-1", principal_id="user-1", device_id="device-1", provider_id="ksu",
        capability="module.inspect", operation="inspect", resource="module:zygisksu",
        scope="read:module:zygisksu", idempotency_key="idem-1",
    )


def grant(**overrides):
    values = dict(
        authorization_id="grant-1", principal_id="user-1", device_id="device-1",
        provider_id="ksu", operation_id="op-1", capability="module.inspect",
        scope="read:module:zygisksu", issued_at=990.0, expires_at=1200.0,
    )
    values.update(overrides)
    return AuthorizationGrant(**values)


class RootExecutionContractTests(unittest.TestCase):
    def test_verified_execution_requires_bound_grant(self):
        provider = FakeProvider()
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant()), clock=lambda: 1000.0)
        result = executor.execute(operation())
        self.assertEqual(result["status"], "VERIFIED_BY_EXECUTION")
        self.assertEqual(provider.calls, 1)

    def test_missing_or_mismatched_grant_never_dispatches(self):
        provider = FakeProvider()
        bad = grant(device_id="other-device")
        executor = GovernedRootExecutor(provider, FakeAuthorizer(bad), clock=lambda: 1000.0)
        with self.assertRaises(RootExecutionRejected):
            executor.execute(operation())
        self.assertEqual(provider.calls, 0)

    def test_expired_grant_never_dispatches(self):
        provider = FakeProvider()
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant(expires_at=999.0)), clock=lambda: 1000.0)
        with self.assertRaises(RootExecutionRejected):
            executor.execute(operation())
        self.assertEqual(provider.calls, 0)

    def test_unverified_result_is_not_success(self):
        provider = FakeProvider(verified=False)
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant()), clock=lambda: 1000.0)
        result = executor.execute(operation())
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], "NOT_PROVEN")

    def test_invalid_timeout_rejected_before_authorization(self):
        provider = FakeProvider()
        op = RootOperation(
            operation_id="op-1", principal_id="user-1", device_id="device-1", provider_id="ksu",
            capability="module.inspect", operation="inspect", resource="module:zygisksu",
            scope="read:module:zygisksu", idempotency_key="idem-1", timeout_seconds=0,
        )
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant()), clock=lambda: 1000.0)
        with self.assertRaises(RootExecutionRejected):
            executor.execute(op)
        self.assertEqual(provider.calls, 0)


    def test_principal_binding_mismatch_never_dispatches(self):
        provider = FakeProvider()
        executor = GovernedRootExecutor(
            provider, FakeAuthorizer(grant(principal_id="other-user")), clock=lambda: 1000.0
        )
        with self.assertRaises(RootExecutionRejected):
            executor.execute(operation())
        self.assertEqual(provider.calls, 0)

    def test_unavailable_capability_never_dispatches(self):
        provider = FakeProvider()
        provider.capabilities = lambda: {"module.inspect": False}
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant()), clock=lambda: 1000.0)
        with self.assertRaises(RootExecutionRejected):
            executor.execute(operation())
        self.assertEqual(provider.calls, 0)

    def test_revoke_delegates_to_provider(self):
        provider = FakeProvider()
        executor = GovernedRootExecutor(provider, FakeAuthorizer(grant()), clock=lambda: 1000.0)
        executor.revoke("grant-1")
        self.assertEqual(provider.revoked, ["grant-1"])


if __name__ == "__main__":
    unittest.main()
