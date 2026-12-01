import unittest
from greeting import format_greeting

class GreetingTests(unittest.TestCase):
    def test_normal_greeting(self):
        self.assertEqual(format_greeting("Ada"), "Hello, Ada.")
    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_greeting("   ")
    #def test_excited_greeting(self):
    #    self.assertEqual(format_greeting("Ada", True), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
