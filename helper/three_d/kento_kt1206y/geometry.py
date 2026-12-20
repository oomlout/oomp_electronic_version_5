"""Simplified KENTO 1206 yellow LED display geometry from datasheet page 2."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid KENTO 1206 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # 3.2 x 1.6 x .9 mm package; central window and exposed end contacts follow the KENTO drawing.
    add('ceramic', cq.Workplane('XY').box(3.2, 1.6, .38).translate((0, 0, .2)).val())
    for x in (-1.25, 1.25):
        add('termination', cq.Workplane('XY').box(.7, 1.6, .02).translate((x, 0, .01)).val())
        add('termination', cq.Workplane('XY').box(.7, 1.6, .02).translate((x, 0, .41)).val())
    add('termination', cq.Workplane('XY').box(.25, .25, .01).translate((0, 0, .426)).val())
    add('coating', cq.Workplane('XY').box(1.8, 1.6, .48).translate((0, 0, .66)).val())
    # The manufacturer drawing shows a triangular cathode indicator at the window corner.
    add('pin_indicator', cq.Workplane('XY').polyline([(-.9, -.8), (-.68, -.8), (-.9, -.58)]).close().extrude(.002).translate((0, 0, .9)).val())
    return dict(groups), np.array([-1.6, -.8, 0.]), np.array([1.6, .8, .9]), {'drawing_based': 1}
