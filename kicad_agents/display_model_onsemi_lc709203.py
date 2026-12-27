"""Draft display-only LC709203 WLCSP9 geometry, datasheet case 567JH.

The 1.76 x 1.60 mm body and nine balls on 0.50 mm pitch follow the
manufacturer drawing. Overall height 0.45 mm and ball stand-off 0.14 mm
are illustrative choices within its stated maxima/ranges. Ball shapes,
coating finish and index diameter are illustrative.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid WLCSP9 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.002, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('coating', cq.Workplane('XY').box(1.76, 1.60, .31).translate((0, 0, .295)).val())
    # Top-view A1 reference is upper left in the manufacturer drawing.
    add('pin_indicator', cq.Workplane('XY').circle(.045).extrude(.001).translate((-.72, .64, .45)).val())
    for x in (-.5, 0, .5):
        for y in (-.5, 0, .5):
            add('termination', cq.Workplane('XY').sphere(.125).translate((x, y, .125)).val())
    return dict(groups), np.array([-.88, -.8, 0.]), np.array([.88, .8, .451]), {'drawing_based': 1}
