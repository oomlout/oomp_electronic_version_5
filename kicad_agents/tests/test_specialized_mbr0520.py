import unittest
import numpy as np
from pathlib import Path
from kicad_agents import specialized_render_dispatch as dispatch
from kicad_agents import display_render_mbr0520_microdot as adapter

class Mbr0520DispatchTests(unittest.TestCase):
    def test_exact_part_only(self):
        self.assertEqual(dispatch._mbr0520_args(adapter.PART, Path('stage')), ['--output','stage'])
        with self.assertRaises(ValueError): dispatch._mbr0520_args('unrelated',Path('stage'))
    def test_dot_and_cathode_orientation_guard(self):
        groups={'coating':{'vertices':[(-1.,-1.,1.),(1.,1.,1.)]},
                'termination':{},'pin_indicator':{'vertices':[(-1.5,0.,1.)],'normals':[(0,0,1)],'triangles':[]}}
        out=adapter.add_microdot(groups,np.array([-1.9,-.8,0]),np.array([1.9,.8,1.26]))
        self.assertEqual(len(out['pin_indicator']['vertices']),26)
        self.assertEqual(len(out['pin_indicator']['triangles']),24)
        self.assertGreater(out['pin_indicator']['vertices'][1][0],0)
        groups['pin_indicator']['vertices']=[(1.5,0.,1.)]
        with self.assertRaises(ValueError): adapter.add_microdot(groups,np.array([-1.9,-.8,0]),np.array([1.9,.8,1.26]))
if __name__=='__main__': unittest.main()
