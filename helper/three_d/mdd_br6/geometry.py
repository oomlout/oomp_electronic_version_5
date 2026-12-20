"""MDD BR-6 bridge, drawing-based display approximation in millimetres."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid BR-6 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.02, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in tri) for tri in triangles)

    body = cq.Workplane('XY').box(15.2, 15.2, 6.35).translate((0, 0, 22.275))
    hole = cq.Workplane('XY').circle(1.8).extrude(6.6).translate((0, 0, 19.0))
    corner = (cq.Workplane('XY').polyline([(-7.6, 7.6), (-6.3, 7.6), (-7.6, 6.3)])
              .close().extrude(6.6).translate((0, 0, 19.0)))
    add('coating', body.cut(hole).cut(corner).val())
    for x in (-5.4, 5.4):
        for y in (-5.4, 5.4):
            add('termination', cq.Workplane('XY').center(x, y).circle(.525).extrude(19.2).val())

    def bar(x, y, length, width, angle=0):
        solid = cq.Workplane('XY').box(length, width, .002).val()
        add('pin_indicator', solid.rotate((0, 0, 0), (0, 0, 1), angle)
            .translate((x, y, 25.4505)))

    bar(-4.65, 4.65, .8, .12)
    bar(-4.65, 4.65, .8, .12, 90)
    bar(4.65, -4.65, .8, .12)
    for x, y in ((4.65, 4.65), (-4.65, -4.65)):
        for dx, dy, angle in ((-.26, -.045, 28), (0, .045, -28), (.26, -.045, 28)):
            bar(x + dx, y + dy, .32, .11, angle)

    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [15.2, 15.2, 25.4515], atol=.001):
        raise ValueError('Unexpected BR-6 display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
