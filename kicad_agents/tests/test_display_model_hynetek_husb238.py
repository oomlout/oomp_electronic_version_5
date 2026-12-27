"""Geometry checks against Hynetek HUSB238 drawing."""
import unittest
import numpy as np
from kicad_agents import display_model_hynetek_husb238 as model

class HUSB238GeometryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.groups,cls.lower,cls.upper,_=model.build()
    def test_bounds_and_index(self):
        self.assertEqual(set(self.groups), {'coating','termination','pin_indicator'})
        self.assertTrue(np.allclose(self.upper-self.lower,[3,3,.751]))
        dot=np.asarray(self.groups['pin_indicator']['vertices'])
        self.assertTrue(np.allclose([(dot[:,i].min()+dot[:,i].max())/2 for i in (0,1)],[-1.08,-1.08],atol=.001))
    def test_pads_on_half_mm_pitch(self):
        pts=np.asarray(self.groups['termination']['vertices'])
        for x in (-1.3,1.3):
            for y in (-1.,-.5,0,.5,1.):
                self.assertTrue(np.any(np.all(np.isclose(pts[:,:2],[x-.2,y-.125],atol=.002),axis=1)))
        # The exposed pad spans the nominal manufacturer dimensions.
        self.assertTrue(np.any(np.all(np.isclose(pts[:,:2],[.85,1.2],atol=.002),axis=1)))

if __name__=='__main__': unittest.main()
