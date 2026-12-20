"""Drawing-based TUOZHAN TZ-L2-05YYBR2TDJ30-001 red LED."""
from collections import defaultdict

def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid radial LED geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.012, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)
    # The cathode is on +X, next to the flange flat and the shorter lead.
    flange = cq.Workplane('XY').circle(2.9).extrude(1.)
    flange = flange.cut(cq.Workplane('XY').box(2., 8., 2.).translate((3.6, 0, .5)))
    tube = cq.Workplane('XY').circle(2.475).extrude(5.025).translate((0, 0, 1.))
    cap = cq.Workplane('XY').sphere(2.475).translate((0, 0, 6.025))
    lens = flange.union(tube).union(cap).val()
    add('coating', lens)
    add('termination', cq.Workplane('XY').box(.5,.5,18.).translate((-1.27, 0, -9.)).val())
    add('termination', cq.Workplane('XY').box(.5,.5,16.).translate((1.27, 0, -8.)).val())
    # Internal supports are representative only; the external drawing does not specify them.
    for x in (-1.27, 1.27):
        add('termination', cq.Workplane('XY').box(.5,.5,3.5).translate((x,0,1.75)).val())
    add('termination', cq.Workplane('XY').box(1.3,.5,.55).translate((.87,0,3.22)).val())
    return dict(groups), np.array([-2.9,-2.9,-18.]), np.array([2.6,2.9,8.5]), {'drawing_based':1}
