"""Drawing-based TUOZHAN TZ-L2-03YYBR2RDJ30-003 red LED."""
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
    flange = cq.Workplane('XY').circle(1.9).extrude(1.)
    flange = flange.cut(cq.Workplane('XY').box(2., 6., 2.).translate((2.5, 0, .5)))
    tube = cq.Workplane('XY').circle(1.5).extrude(2.8).translate((0, 0, 1.))
    cap = cq.Workplane('XY').sphere(1.5).translate((0, 0, 3.8))
    lens = flange.union(tube).union(cap).val()
    add('coating', lens)
    add('termination', cq.Workplane('XY').box(.5,.5,18.).translate((-1.27, 0, -9.)).val())
    add('termination', cq.Workplane('XY').box(.5,.5,16.).translate((1.27, 0, -8.)).val())
    # Internal supports are representative only; the external drawing does not specify them.
    for x in (-1.27, 1.27):
        add('termination', cq.Workplane('XY').box(.35,.35,2.5).translate((x,0,1.25)).val())
    add('termination', cq.Workplane('XY').box(1.0,.5,.4).translate((.9,0,2.3)).val())
    return dict(groups), np.array([-1.9,-1.9,-18.]), np.array([1.52,1.9,5.3]), {'drawing_based':1}
