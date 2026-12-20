"""MDD BR-8 bridge, drawing-based display approximation in millimetres."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid BR-8 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.02, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in tri) for tri in triangles)

    body = cq.Workplane('XY').box(19.05, 19.05, 6.975).translate((0, 0, 22.5875))
    hole = cq.Workplane('XY').circle(1.8).extrude(7.2).translate((0, 0, 19.0))
    corner = (cq.Workplane('XY').polyline([(-9.525, 9.525), (-8.025, 9.525), (-9.525, 8.025)])
              .close().extrude(7.2).translate((0, 0, 19.0)))
    add('coating', body.cut(hole).cut(corner).val())
    for x in (-6.35, 6.35):
        for y in (-6.35, 6.35):
            add('termination', cq.Workplane('XY').center(x, y).circle(.625).extrude(19.2).val())

    def bar(x, y, length, width, angle=0):
        solid = cq.Workplane('XY').box(length, width, .002).val()
        add('pin_indicator', solid.rotate((0, 0, 0), (0, 0, 1), angle)
            .translate((x, y, 26.0755)))

    bar(-5.5, 5.5, .8, .12)
    bar(-5.5, 5.5, .8, .12, 90)
    bar(5.5, -5.5, .8, .12)
    for x, y in ((5.5, 5.5), (-5.5, -5.5)):
        for dx, dy, angle in ((-.26, -.045, 28), (0, .045, -28), (.26, -.045, 28)):
            bar(x + dx, y + dy, .32, .11, angle)

    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [19.05, 19.05, 26.0765], atol=.001):
        raise ValueError('Unexpected BR-8 display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
