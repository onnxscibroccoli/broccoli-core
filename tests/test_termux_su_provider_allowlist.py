import unittest

from runtime.android.termux_su_provider import TermuxSuProvider


class TermuxSuProviderAllowlistTests(unittest.TestCase):
    def test_every_allowed_command_has_a_root_identity_guard(self):
        self.assertTrue(TermuxSuProvider._OPERATIONS)
        for operation, (capability, command) in TermuxSuProvider._OPERATIONS.items():
            with self.subTest(operation=operation):
                self.assertTrue(capability)
                self.assertTrue(command.startswith("id -u; "))
                self.assertNotIn("{", command)
                self.assertNotIn("}", command)


if __name__ == "__main__":
    unittest.main()
