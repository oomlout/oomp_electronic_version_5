"""Draft HUSB238 display model from Hynetek Rev. 2.5 pp. 13-14.

Nominal 3 x 3 x 0.75 mm body, 0.5 mm pitch, 0.4 x 0.25 mm pads and
1.7 x 2.4 mm exposed pad follow the manufacturer drawing. Pin-one mark
size, depth, pad thickness, pad notch size and finishes are illustrative.
Not a footprint or a manufacturing model.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups=defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid(): raise ValueError('Invalid HUSB238 display geometry')
        for face in solid.Faces():
            verts, tris=face.tessellate(.003,.08);g=groups[role];offset=len(g['vertices'])
            g['vertices'].extend(v.toTuple() for v in verts)
            g['normals'].extend(face.normalAt(v).toTuple() for v in verts)
            g['triangles'].extend(tuple(offset+i for i in t) for t in tris)
    add('coating',cq.Workplane('XY').box(3,3,.745).translate((0,0,.3775)).val())
    # Figure 6 positions the index below-left of upright HUSB238.
    add('pin_indicator',cq.Workplane('XY').circle(.10).extrude(.001).translate((-1.08,-1.08,.75)).val())
    for x in (-1.30,1.30):
        for y in (-1.,-.5,0,.5,1.):
            add('termination',cq.Workplane('XY').box(.4,.25,.005).translate((x,y,.0025)).val())
    # Illustrative notch marks pin-one side of the exposed pad.
    exposed=cq.Workplane('XY').box(1.7,2.4,.005).translate((0,0,.0025))
    exposed=exposed.cut(cq.Workplane('XY').circle(.15).extrude(.01).translate((-.85,-.95,0)))
    add('termination',exposed.val())
    return dict(groups),np.array([-1.5,-1.5,0.]),np.array([1.5,1.5,.751]),{'drawing_based':1}
