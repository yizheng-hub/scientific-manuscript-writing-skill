import unittest
import numpy as np
from paired_evidence import composition, contrasts


class EvidenceTests(unittest.TestCase):
    def test_weighting_and_direction(self):
        data = np.array([[1,-1,-2],[1,2,-1]])
        report = contrasts(data, ["a","a","b"])
        self.assertAlmostEqual(sum(x["contribution"] for x in report.values()), data.mean())
        self.assertEqual(report["a"]["units_up"], 1)
        self.assertEqual(report["a"]["pairs_up"], 3)

    def test_ties(self):
        x = np.array([[-1,-1,0,1]])
        y = np.array([[0,1,0,1]])
        np.testing.assert_array_equal(composition(x,y),100*np.eye(4))

    def test_bad_pair(self):
        with self.assertRaises(ValueError):
            composition([[1]], [[2,3]])
        with self.assertRaises(ValueError):
            contrasts([[1,np.nan]], ["a","b"])
