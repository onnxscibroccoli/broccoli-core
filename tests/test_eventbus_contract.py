"""Offline acceptance tests for the canonical EventBus contract."""
import unittest
from concurrent.futures import ThreadPoolExecutor

from runtime.eventbus import EventBus
from runtime.event_bus import EventBus as CompatibilityBus


class EventBusContractTests(unittest.TestCase):
    def test_compatibility_alias(self):
        self.assertIs(EventBus, CompatibilityBus)

    def test_idempotent_subscription_and_removal(self):
        bus = EventBus()
        seen = []
        callback = seen.append
        self.assertTrue(bus.subscribe("demo", callback))
        self.assertFalse(bus.subscribe("demo", callback))
        self.assertTrue(bus.subscribe("*", callback))
        event = bus.emit("demo", {"value": 1})
        self.assertEqual(seen, [event])
        self.assertTrue(bus.unsubscribe("demo", callback))
        self.assertFalse(bus.unsubscribe("demo", callback))
        self.assertEqual(bus.topics(), ["*"])
        self.assertTrue(bus.unsubscribe("*", callback))
        self.assertEqual(bus.topics(), [])

    def test_literal_wildcard_once(self):
        bus = EventBus()
        seen = []
        bus.subscribe("*", seen.append)
        bus.publish("*")
        self.assertEqual(len(seen), 1)

    def test_failure_isolated_and_logs_redacted(self):
        bus = EventBus()
        seen = []
        def broken(event):
            raise RuntimeError("PRIVATE_FIXTURE")
        bus.subscribe("demo", broken)
        bus.subscribe("demo", seen.append)
        with self.assertLogs("EventBus", level="ERROR") as logs:
            bus.publish("demo", {"text": "PRIVATE_FIXTURE"})
        self.assertEqual(len(seen), 1)
        self.assertNotIn("PRIVATE_FIXTURE", str(logs.output))
        self.assertEqual(bus.metrics(), {"published": 1, "delivered": 1,
                         "failed": 1, "topics": 1, "subscriptions": 2})

    def test_callback_can_unsubscribe_and_publish(self):
        bus = EventBus()
        seen = []
        def callback(event):
            seen.append(event.topic)
            bus.unsubscribe("outer", callback)
            bus.publish("inner")
        bus.subscribe("outer", callback)
        bus.subscribe("inner", lambda event: seen.append(event.topic))
        bus.publish("outer")
        bus.publish("outer")
        self.assertEqual(seen, ["outer", "inner"])

    def test_concurrent_publication_counters(self):
        bus = EventBus()
        bus.subscribe("demo", lambda event: None)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda _: bus.publish("demo"), range(100)))
        self.assertEqual(bus.metrics()["published"], 100)
        self.assertEqual(bus.metrics()["delivered"], 100)
        self.assertEqual(bus.metrics()["failed"], 0)

    def test_invalid_subscription(self):
        bus = EventBus()
        with self.assertRaises(ValueError):
            bus.subscribe("", lambda e: None)
        with self.assertRaises(TypeError):
            bus.subscribe("demo", None)
        with self.assertRaises(ValueError):
            bus.publish(None)


if __name__ == "__main__":
    unittest.main()
