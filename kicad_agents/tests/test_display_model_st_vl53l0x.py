"""Check drawing-based VL53L0X display envelope and optical/contact features."""
import unittest
import numpy as np
from kicad_agents.display_model_st_vl53l0x import build


class VL53L0XGeometryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.groups, cls.lower, cls.upper, _ = build()

    def test_envelope_and_material_regions(self):
        self.assertEqual(set(self.groups), {'coating', 'ceramic', 'termination', 'pin_indicator'})
        vertices=np.asarray([v for group in self.groups.values() for v in group['vertices']])
        np.testing.assert_allclose(vertices.min(axis=0),[-2.2,-1.2,0],atol=1e-6)
        np.testing.assert_allclose(vertices.max(axis=0),[2.2,1.2,1],atol=1e-6)

    def test_two_apertures_and_twelve_contacts(self):
        points=np.asarray(self.groups['pin_indicator']['vertices'])
        left=points[points[:,0]<0];right=points[points[:,0]>0]
        self.assertAlmostEqual((left[:,0].min()+left[:,0].max())/2,-1.5,places=3)
        self.assertAlmostEqual((right[:,0].min()+right[:,0].max())/2,1.5,places=3)
        self.assertAlmostEqual(left[:,0].max()-left[:,0].min(),.19,places=2)
        self.assertAlmostEqual(right[:,0].max()-right[:,0].min(),.39,places=2)
        self.assertEqual(len(self.groups['termination']['triangles']),12*12)


if __name__ == '__main__':
    unittest.main()
