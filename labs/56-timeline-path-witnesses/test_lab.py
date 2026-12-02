import unittest
from lab import witness

class Tests(unittest.TestCase):
    def test_transitive(self):
        self.assertEqual(witness([("a","b","s1"),("b","c","s2")],"a","c"),
                         [("a","b","s1"),("b","c","s2")])

    def test_shortest(self):
        self.assertEqual(witness([("a","b","s1"),("b","c","s2"),("a","c","s3")],"a","c"),
                         [("a","c","s3")])

    def test_cycle(self):
        self.assertIsNone(witness([("a","b","s1"),("b","a","s2")],"a","c"))

    def test_direction(self):
        self.assertIsNone(witness([("a","b","s1")],"b","a"))

    def test_same(self):
        with self.assertRaises(ValueError):
            witness([], "a", "a")

if __name__ == "__main__":
    unittest.main()
