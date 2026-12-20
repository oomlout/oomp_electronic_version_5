"""Drawing-based XINGLIGHT XL-502SURD red LED."""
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
    # The cathode is on +X at the shorter lead; the drawing shows a round flange.
    flange = cq.Workplane('XY').circle(2.75).extrude(1.)
    tube = cq.Workplane('XY').circle(2.5).extrude(5.2).translate((0, 0, 1.))
    cap = cq.Workplane('XY').sphere(2.5).translate((0, 0, 6.2))
    lens = flange.union(tube).union(cap).val()
    add('coating', lens)
    add('termination', cq.Workplane('XY').box(.5,.5,18.).translate((-1.27, 0, -9.)).val())
    add('termination', cq.Workplane('XY').box(.5,.5,16.).translate((1.27, 0, -8.)).val())
    # Internal supports are representative only; the external drawing does not specify them.
    for x in (-1.27, 1.27):
        add('termination', cq.Workplane('XY').box(.35,.35,2.5).translate((x,0,1.25)).val())
    add('termination', cq.Workplane('XY').box(1.0,.5,.4).translate((.9,0,2.3)).val())
    return dict(groups), np.array([-2.75,-2.75,-18.]), np.array([2.75,2.75,8.7]), {'drawing_based':1}
