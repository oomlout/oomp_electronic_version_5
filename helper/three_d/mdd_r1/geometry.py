"""MDD 1A7G R-1 display geometry, based on manufacturer datasheet p. 1.

Body 3.20 x 2.45 mm, leads 0.60 mm diameter. Leads are trimmed to 6 mm
for display; the manufacturer specifies at least 25.4 mm on each end.
The band width and end transitions are simplified, not manufacturer CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, start, length, radius):
        solid = cq.Solid.makeCylinder(radius, length, cq.Vector(start, 0, 1.225), cq.Vector(1, 0, 0))
        if not solid.isValid():
            raise ValueError('Invalid R-1 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('termination', -6., 6., .30)
    add('coating', 0, .20, 1.225)
    add('pin_indicator', .20, .30, 1.225)
    add('coating', .50, 2.70, 1.225)
    add('termination', 3.20, 6., .30)
    return dict(groups), np.array([-6., -1.225, 0.]), np.array([9.20, 1.225, 2.45]), {'drawing_based': 1}
