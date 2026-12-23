import unittest

from greet import greet


class GreetTests(unittest.TestCase):
    def test_name(self):  # TEST-001
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_empty_name(self):  # TEST-002
        self.assertEqual(greet(" "), "Hello, there!")


if __name__ == "__main__":
    unittest.main()
