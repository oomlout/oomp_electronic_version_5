"""Draft TB6612FNG display model from Toshiba SSOP24-P-300-0.65A.

Dimensions and lead pitch follow datasheet p. 8. Mould rounding, lead
cross-section and index size are illustrative, not fabrication geometry.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid Toshiba SSOP geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    body = cq.Workplane('XY').box(5.6, 7.8, 1.2).edges().chamfer(.06).translate((0, 0, .7)).val()
    add('coating', body)
    for side in (-1, 1):
        profile = [(side*x, z) for x, z in [(2.7, .77), (3.02, .77), (3.25, .15),
                    (3.8, .15), (3.8, 0), (3.12, 0), (2.9, .62), (2.7, .62)]]
        for index in range(12):
            y = (index - 5.5) * .65
            lead = cq.Workplane('XZ').polyline(profile).close().extrude(.22).translate((0, y + .11, 0)).val()
            add('termination', lead)
    marker = cq.Workplane('XY').circle(.20).extrude(.001).translate((-2.12, 3.22, 1.3)).val()
    add('pin_indicator', marker)
    return dict(groups), np.array([-3.8, -3.9, 0.]), np.array([3.8, 3.9, 1.301]), {'drawing_based': 1}
