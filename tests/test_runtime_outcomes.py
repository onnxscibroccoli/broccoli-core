"""Offline regression tests for outcome integrity. No device actions."""
import unittest
from unittest.mock import patch

from runtime.automation.engine import AutomationEngine
from runtime.intent_schema import IntentSchemaEngine
from runtime.kernel import Kernel


class OutcomeContractTests(unittest.TestCase):
    def test_stubs_fail_and_health_identifies_them(self):
        engine = AutomationEngine()
        for name in ("reminder.set", "calendar.open", "search_memory"):
            with self.subTest(name=name):
                result = engine.run(name)
                self.assertFalse(result["ok"])
                self.assertTrue(result["stub"])
                self.assertIn(name, engine.health()["unimplemented_intents"])
                self.assertNotIn("opened", result)
                self.assertNotIn("scheduled", result)

    def test_invalid_and_simulated_results_are_not_success(self):
        engine = AutomationEngine()
        for result in (None, "yes", {"ok": "true"}, {"ok": True, "simulated": True}):
            with self.subTest(result=result):
                engine.register("fixture", lambda ctx: result)
                self.assertFalse(engine.run("fixture")["ok"])
        with patch("runtime.automation.engine.notify", return_value={"ok": True, "simulated": True}):
            self.assertFalse(engine.run("notification")["ok"])

    def test_dry_run_does_not_call_device(self):
        engine = AutomationEngine()
        with patch("runtime.automation.engine.bluetooth_set") as device:
            self.assertTrue(engine.run("bluetooth.on", {"dry_run": True})["ok"])
            device.assert_not_called()

    def test_missing_executor_preflight_prevents_partial_mutation(self):
        engine = IntentSchemaEngine()
        calls = []
        engine.register_executor("bluetooth.on", lambda step: calls.append(step) or True)
        result = engine.run("turn on bluetooth", dry_run=False)
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["missing_executors"], ["notification"])
        self.assertEqual(calls, [])

    def test_failure_stops_dependent_notification(self):
        for outcome in (False, {"ok": False}, {"ok": True, "simulated": True}, "success"):
            with self.subTest(outcome=outcome):
                engine = IntentSchemaEngine()
                calls = []
                engine.register_executor("bluetooth.on", lambda step: outcome)
                engine.register_executor("notification", lambda step: calls.append(step) or True)
                result = engine.run("turn on bluetooth", dry_run=False)
                self.assertEqual(result["status"], "partial")
                self.assertTrue(result["steps"][1]["skipped"])
                self.assertEqual(calls, [])

    def test_exception_stops_following_step_without_leaking_message(self):
        engine = IntentSchemaEngine()
        def fail(step):
            raise ValueError("private fixture")
        engine.register_executor("bluetooth.on", fail)
        engine.register_executor("notification", lambda step: self.fail("must not run"))
        result = engine.run("turn on bluetooth", dry_run=False)
        self.assertEqual(result["steps"][0]["error"], "ValueError")
        self.assertTrue(result["steps"][1]["skipped"])

    def test_unknown_intent_is_not_completion(self):
        for dry in (True, False):
            result = Kernel().tick("zzzx qqqy", dry_run=dry)
            self.assertFalse(result["ok"])
            self.assertEqual(result["schema_run"]["status"], "unresolved")

    def test_kernel_reminder_cannot_claim_success_or_notify(self):
        kernel = Kernel()
        with patch("runtime.automation.engine.notify") as notify:
            result = kernel.tick("set a reminder", dry_run=False)
            self.assertFalse(result["ok"])
            self.assertEqual(result["schema_run"]["status"], "partial")
            notify.assert_not_called()

    def test_valid_boolean_executors_preserve_success(self):
        engine = IntentSchemaEngine()
        engine.register_executor("bluetooth.on", lambda step: True)
        engine.register_executor("notification", lambda step: {"ok": True})
        self.assertEqual(engine.run("turn on bluetooth", dry_run=False)["status"], "done")


if __name__ == "__main__":
    unittest.main()
