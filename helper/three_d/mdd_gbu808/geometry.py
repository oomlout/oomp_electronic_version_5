"""Drawing-based GBU808 illustration, face upwards and leads to the left."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid GBU display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.02, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Rotated from the drawing: x points from the leads toward the top;
    # y follows its front-view left-to-right polarity order, - ~ ~ +.
    body = cq.Workplane('XY').box(18.7, 22.0, 3.45).translate((0, 0, 1.725))
    chamfer = (cq.Workplane('XY').polyline([(9.35,11), (6.15,11), (9.35,7.8)])
               .close().extrude(3.6))
    slot = cq.Workplane('XY').center(1.65, 0).slot2D(5.8, 3.8, 0).extrude(3.6)
    add('coating', body.cut(chamfer).cut(slot).val())
    for y in (-7.575, -2.525, 2.525, 7.575):
        pin = cq.Workplane('XY').box(17.9, 1.05, .51).translate((-18.2, y, .255))
        add('termination', pin.val())

    def bar(x, y, length, width):
        add('pin_indicator', cq.Workplane('XY').box(length, width, .002)
            .translate((x, y, 3.451)).val())
    bar(-7.3, -7.575, .16, 1.0)
    bar(-7.3, 7.575, .16, 1.0)
    bar(-7.3, 7.575, 1.0, .16)
    for y in (-2.525, 2.525):
        # A small AC sign, approximated by three sloping strokes.
        for dx, dy, angle in ((-.05,-.28,28), (.05,0,-28),(-.05,.28,28)):
            solid = cq.Workplane('XY').box(.14, .32, .002).val()
            add('pin_indicator', solid.rotate((0,0,0),(0,0,1),angle)
                .translate((-7.3+dx,y+dy,3.451)))

    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper-lower, [36.5, 22.0, 3.452], atol=.001):
        raise ValueError(f'Unexpected GBU envelope: {upper-lower}')
    return dict(groups), lower, upper, {'drawing_based': 1}
