"""Unregistered ENS160 display model based on datasheet pp. 39–41.

The 3 mm square body, nominal 0.83 mm height, nine 0.7 mm square pads
on 1.05 mm pitch, 0.3 mm vent and pin-one corner follow the drawing.
Lid/base split, finish, vent depth and index appearance are illustrative.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid ENS160 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(3, 3, .13).translate((0, 0, .065)).val())
    cap = (cq.Workplane('XY').box(2.8, 2.8, .7).edges('|Z').fillet(.22)
           .translate((0, 0, .48)))
    vent = cq.Workplane('XY').circle(.15).extrude(.3).translate((-.7, .7, .53))
    add('coating', cap.cut(vent).val())
    add('pin_indicator', cq.Workplane('XY').circle(.148).extrude(.001).translate((-.7, .7, .53)).val())
    # Pin-one corner follows the top view, at the same corner as the aperture.
    add('pin_indicator', cq.Workplane('XY').circle(.045).extrude(.001).translate((-1.27, 1.27, .83)).val())
    for x in (-1.05, 0, 1.05):
        for y in (-1.05, 0, 1.05):
            add('termination', cq.Workplane('XY').box(.7, .7, .005).translate((x, y, -.0025)).val())
    return dict(groups), np.array([-1.5, -1.5, -.005]), np.array([1.5, 1.5, .831]), {'drawing_based': 1}
