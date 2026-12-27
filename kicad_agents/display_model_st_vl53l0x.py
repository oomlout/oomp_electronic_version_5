"""Draft VL53L0X display-only model, ST DS11555 Rev.6 pp. 25-26.

4.4 x 2.4 x 1 mm nominal envelope, two apertures 3 mm apart and 12 contacts
follow the manufacturer drawing. Aperture recess depth, edge finish, substrate
construction and contact thickness are illustrative; not a footprint model.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups=defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid(): raise ValueError('Invalid VL53L0X display geometry')
        for face in solid.Faces():
            vertices, triangles=face.tessellate(.003,.08)
            group=groups[role];offset=len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset+i for i in t) for t in triangles)
    # Drawing top view: small receiver and larger emitter apertures, 3 mm apart.
    body=cq.Workplane('XY').box(4.4,2.4,.90).translate((0,0,.55))
    add('ceramic',cq.Workplane('XY').box(4.4,2.4,.095).translate((0,0,.0525)).val())
    for x,r in ((-1.5,.10),(1.5,.20)):
        body=body.cut(cq.Workplane('XY').circle(r).extrude(.12).translate((x,0,.90)))
        add('pin_indicator',cq.Workplane('XY').circle(r-.005).extrude(.005).translate((x,0,.90)).val())
    add('coating',body.val())
    # Landing-face contact sizes, locations and pitch from p.25; thickness is illustrative.
    for x in (-1.6,-.8,0,.8,1.6):
        for y in (-.8,.8):
            add('termination',cq.Workplane('XY').box(.5,.5,.005).translate((x,y,.0025)).val())
    for x in (-1.6,1.6):
        add('termination',cq.Workplane('XY').box(.5,.5,.005).translate((x,0,.0025)).val())
    return dict(groups),np.array([-2.2,-1.2,0.]),np.array([2.2,1.2,1.]),{'drawing_based':1}
