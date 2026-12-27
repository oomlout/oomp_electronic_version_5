"""Manufacturer drawing checks for the draft AHT20 display model."""
import unittest
import numpy as np
from kicad_agents import display_model_aosong_aht20 as model

class AHT20ModelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.groups, cls.lower, cls.upper, _ = model.build()

    def test_overall_envelope_and_roles(self):
        self.assertEqual(set(self.groups), {"coating", "ceramic", "termination", "pin_indicator"})
        self.assertTrue(np.allclose(self.upper-self.lower, [3,3,1]))
        v=np.asarray([v for group in self.groups.values() for v in group["vertices"]])
        self.assertTrue(np.allclose(v.min(axis=0),self.lower))
        self.assertTrue(np.allclose(v.max(axis=0),self.upper))

    def test_six_pad_positions_and_vent(self):
        pad=np.asarray(self.groups["termination"]["vertices"])
        self.assertEqual(len(pad), 144)
        self.assertEqual(set(np.round(pad[:,0],3)), {-1.275,-.725,.725,1.275})
        self.assertEqual(set(np.round(pad[:,1],3)), {-1.2,-.8,-.2,.2,.8,1.2})
        vent=np.asarray(self.groups["pin_indicator"]["vertices"])
        self.assertTrue(np.allclose(vent.max(axis=0)[:2]-vent.min(axis=0)[:2], [1.09,.39], atol=.002))
        self.assertAlmostEqual((vent[:,1].max()+vent[:,1].min())/2,.8,places=3)

if __name__ == "__main__": unittest.main()
