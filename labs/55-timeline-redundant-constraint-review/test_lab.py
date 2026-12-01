from lab import implied_without_edge
import unittest
class Tests(unittest.TestCase):
    def test_redundant(self):
        self.assertTrue(implied_without_edge([("a","b"),("b","c"),("a","c")],("a","c")))
    def test_essential(self):
        self.assertFalse(implied_without_edge([("a","b")],("a","b")))
    def test_cycle(self):
        self.assertFalse(implied_without_edge([("a","b"),("b","a")],("a","c")))
    def test_no_mutation(self):
        edges=[("a","b")]
        implied_without_edge(edges,("a","b"))
        self.assertEqual(edges,[("a","b")])

if __name__ == '__main__':
    unittest.main()
