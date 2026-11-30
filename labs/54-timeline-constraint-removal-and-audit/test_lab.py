import unittest
from timeline import audit, relation

class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.edges = [("e1","A","B"),("e2","B","C"),("e3","C","A")]
    def test_conditional_order(self):
        self.assertEqual(audit(self.edges,"A","C",{"e3"}),
                         {"before":"conflict","after":"before","excluded":["e3"]})
        self.assertEqual(len(self.edges),3)
    def test_redundant_observation(self):
        self.assertEqual(audit(self.edges+[("e4","C","A")],"A","C",{"e3"})["after"],"conflict")
    def test_unknown(self):
        self.assertEqual(relation(self.edges,"A","D"),"unknown")
    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            audit(self.edges,"A","C",{"missing"})

if __name__ == "__main__":
    unittest.main()
