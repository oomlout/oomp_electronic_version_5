"""Unregistered MMC5983MA display geometry, MEMSIC Rev. A pp. 9 and 20.

The 3 x 3 x 1 mm envelope, sixteen 0.325 x 0.250 mm contacts on
0.5 mm pitch and pin-one corner follow the drawing. Index size, metal
thickness, edge finish and materials are illustrative.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid MMC5983 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('coating', cq.Workplane('XY').box(3, 3, .995).translate((0, 0, .5025)).val())
    # The upright text's pin-one index is above and to its right.
    add('pin_indicator', cq.Workplane('XY').circle(.09).extrude(.001).translate((.65, .65, 1)).val())
    for p in (-.75, -.25, .25, .75):
        for edge in (-1.1, 1.1):
            add('termination', cq.Workplane('XY').box(.325, .25, .005).translate((edge, p, .0025)).val())
            add('termination', cq.Workplane('XY').box(.25, .325, .005).translate((p, edge, .0025)).val())
    return dict(groups), np.array([-1.5, -1.5, 0.]), np.array([1.5, 1.5, 1.001]), {'drawing_based': 1}
