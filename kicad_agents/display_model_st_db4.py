"""Dimensioned display illustration of the ST DB4 DO-35 DIAC.

The manufacturer drawing specifies a 3.05–4.50 mm long, 1.53–2.00 mm
diameter body and 0.458–0.558 mm leads at least 28 mm long.  The leads
here are trimmed to 6 mm for readability.  This is not manufacturer CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, start, length, radius):
        solid = cq.Solid.makeCylinder(radius, length, cq.Vector(start, 0, .875), cq.Vector(1, 0, 0))
        if not solid.isValid():
            raise ValueError('Invalid DB4 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('termination', -6., 6., .25)
    add('coating', 0., 3.8, .875)
    add('termination', 3.8, 6., .25)
    return dict(groups), np.array([-6., -.875, 0.]), np.array([9.8, .875, 1.75]), {'drawing_based': 1}
