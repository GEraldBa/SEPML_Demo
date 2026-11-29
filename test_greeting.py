import unittest
from greeting import format_greeting

class GreetingTests(unittest.TestCase):
    def test_normal_greeting(self):
        self.assertEqual(format_greeting("Ada"), "Hello, Ada.")
    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_greeting("   ")

if __name__ == "__main__":
    unittest.main()
