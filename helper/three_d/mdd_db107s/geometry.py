"""Draft MDD DBS surface-mount bridge, in millimetres; display only."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid DBS display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + i for i in triangle) for triangle in triangles)

    # The 0.1 mm body clearance is within the specified 0.05–0.20 mm.
    add('coating', cq.Workplane('XY').box(8.15, 6.35, 2.60)
        .translate((0, 0, 1.40)).val())
    # Simplified gull-wing contacts: 5.1 mm pitch and 9.95 mm total span.
    for x in (-2.55, 2.55):
        for sign in (-1, 1):
            points = [(3.05, 1.10), (3.28, 1.10), (3.72, .25),
                      (4.975, .25), (4.975, 0), (3.56, 0), (3.05, .85)]
            if sign < 0:
                points = [(-y, z) for y, z in reversed(points)]
            lead = cq.Workplane('YZ', origin=(x - .52, 0, 0)).polyline(points).close().extrude(1.04).val()
            add('termination', lead)

    # Looking down on the top face, pin 2 (−) and pin 1 (+) are on
    # the positive-Y side; pins 3 and 4 (~) are on the negative-Y side.
    # These thin bars are illustrative printed marks, not raised features.
    def ink_bar(x, y, length, width, angle=0):
        bar = cq.Workplane('XY').box(length, width, .002).val()
        bar = bar.rotate((0, 0, 0), (0, 0, 1), angle).translate((x, y, 2.7005))
        add('pin_indicator', bar)

    ink_bar(-2.55, 2.10, .58, .10)
    ink_bar(2.55, 2.10, .58, .10)
    ink_bar(2.55, 2.10, .58, .10, 90)
    for x in (-2.55, 2.55):
        for dx, dy, angle in ((-.22, -.035, 28), (0, .035, -28), (.22, -.035, 28)):
            ink_bar(x + dx, -2.10 + dy, .27, .10, angle)

    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [8.15, 9.95, 2.7015], atol=.001):
        raise ValueError('Unexpected DBS display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
