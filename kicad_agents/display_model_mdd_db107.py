"""MDD DB107 four-lead bridge; approximate display geometry in mm."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid DB107 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + i for i in triangle) for triangle in triangles)

    add('coating', cq.Workplane('XY').box(8.305, 6.35, 2.8)
        .translate((0, 0, 5.65)).val())
    # Pins exit opposite edges. A short illustrative shoulder joins each pin
    # to the body; lead length is measured down from the body underside.
    for x in (-2.55, 2.55):
        for sign in (-1, 1):
            y = sign * 3.895
            pin = cq.Workplane('XY').center(x, y).circle(.23).extrude(4.50).val()
            add('termination', pin)
            shoulder = (cq.Workplane('XY').box(.46, .95, .46)
                        .translate((x, sign * 3.54, 4.34)).val())
            add('termination', shoulder)

    def ink_bar(x, y, length, width, angle=0):
        bar = cq.Workplane('XY').box(length, width, .002).val()
        bar = bar.rotate((0, 0, 0), (0, 0, 1), angle).translate((x, y, 7.0505))
        add('pin_indicator', bar)

    ink_bar(-2.55, 2.10, .58, .10)
    ink_bar(2.55, 2.10, .58, .10)
    ink_bar(2.55, 2.10, .58, .10, 90)
    for x in (-2.55, 2.55):
        for dx, dy, angle in ((-.22, -.035, 28), (0, .035, -28), (.22, -.035, 28)):
            ink_bar(x + dx, -2.10 + dy, .27, .10, angle)

    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [8.305, 8.25, 7.0515], atol=.001):
        raise ValueError('Unexpected DB107 display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
