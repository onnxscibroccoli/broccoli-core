# Canonical EventBus contract

The canonical implementation is `runtime/eventbus/bus.py`; `runtime/event_bus/__init__.py` re-exports it for compatibility. The original historical single-file bus and other artifacts are retained.

## Lifecycle
- `subscribe(topic, callback)` returns true for a new registration and false for a duplicate.
- `unsubscribe(topic, callback)` returns true for removal and false for a missing registration. Empty topics are removed.
- `publish` and `emit` return the existing Event shape. Exact-topic and wildcard subscriptions to the same callback yield one invocation per publication.
- Subscriber snapshots are taken under lock; callbacks run outside the lock. Removal cannot cancel a callback already captured in a publication snapshot.
- One ordinary callback exception does not prevent later callbacks. Only a generic failure message is logged, without payload, callback repr or exception text.
- `metrics()` provides aggregate published, delivered, failed, topics and subscriptions counters. Concurrent snapshots can include in-flight deliveries.

## Limits
The bus is synchronous and process-local. It does not guarantee durable, ordered cross-thread, exactly-once or authorized execution. Event payloads remain shared for compatibility and must be treated as read-only by subscribers. No device interaction or network call is added here. Governor policy and persistent recovery remain separate contracts.

## Acceptance
`python -m unittest tests.test_eventbus_contract -v` runs seven offline tests. CI also runs reviewed pytest-style kernel, automation dry-run and provider-manager contracts. Unittest discovery alone does not execute plain pytest functions; the wider pytest inventory still needs review and coverage reconciliation. Production readiness requires more than this increment.
