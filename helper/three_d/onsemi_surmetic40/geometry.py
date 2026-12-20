"""Drawing-based onsemi SURMETIC 40 axial diode, dimensions in mm.

Based on the 1N53 series datasheet, case 017AA, page 7.  The body is
8.65 by 3.50. The 1.00 mm diameter leads are shown trimmed to 6.00 mm
each for a readable close-up; supplied leads are at least 25.40 mm long.
The band and end transitions are simplified, not manufacturer CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, start, length, radius):
        solid = cq.Solid.makeCylinder(radius, length, cq.Vector(start, 0, 1.75), cq.Vector(1, 0, 0))
        if not solid.isValid():
            raise ValueError('Invalid SURMETIC 40 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('termination', -6., 6., .5)
    add('coating', 0, .50, 1.75)
    add('pin_indicator', .50, .75, 1.75)
    add('coating', 1.25, 7.40, 1.75)
    add('termination', 8.65, 6., .5)
    return dict(groups), np.array([-6., -1.75, 0.]), np.array([14.65, 1.75, 3.5]), {'drawing_based': 1}
