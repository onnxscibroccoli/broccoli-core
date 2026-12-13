"""Canonical synchronous in-process event bus.

Delivery is best effort, not a durable queue or an authorization mechanism.
Subscription changes take effect on the next publication snapshot.
"""
import logging
from collections import defaultdict
from threading import Lock
from .event import Event


class EventBus:
    def __init__(self):
        self._subs = defaultdict(list)
        self._lock = Lock()
        self._log = logging.getLogger("EventBus")
        self._published = 0
        self._delivered = 0
        self._failed = 0

    def subscribe(self, topic, callback):
        """Register a callback once per topic; return whether it was added."""
        if not isinstance(topic, str) or not topic:
            raise ValueError("topic must be a nonempty string")
        if not callable(callback):
            raise TypeError("callback must be callable")
        with self._lock:
            if callback in self._subs[topic]:
                return False
            self._subs[topic].append(callback)
        return True

    def unsubscribe(self, topic, callback):
        """Remove an existing subscription without creating empty topics."""
        with self._lock:
            callbacks = self._subs.get(topic)
            if not callbacks or callback not in callbacks:
                return False
            callbacks.remove(callback)
            if not callbacks:
                del self._subs[topic]
            return True

    def emit(self, topic, payload=None, source="legacy"):
        return self.publish(topic, payload if payload is not None else {}, source=source)

    def publish(self, topic, payload=None, source="unknown"):
        if not isinstance(topic, str) or not topic:
            raise ValueError("topic must be a nonempty string")
        if payload is None:
            payload = {}
        event = Event(topic=topic, payload=payload, source=source)
        with self._lock:
            self._published += 1
            callbacks = list(self._subs.get(topic, ()))
            if topic != "*":
                for callback in self._subs.get("*", ()):
                    if callback not in callbacks:
                        callbacks.append(callback)
        for callback in callbacks:
            try:
                callback(event)
            except Exception:
                with self._lock:
                    self._failed += 1
                # Exception messages and callback reprs can contain private data.
                self._log.error("Event subscriber failed")
            else:
                with self._lock:
                    self._delivered += 1
        return event

    def topics(self):
        with self._lock:
            return list(self._subs.keys())

    def metrics(self):
        """Return aggregate counters without event content or subscriber identities."""
        with self._lock:
            return {
                "published": self._published,
                "delivered": self._delivered,
                "failed": self._failed,
                "topics": len(self._subs),
                "subscriptions": sum(len(v) for v in self._subs.values()),
            }
