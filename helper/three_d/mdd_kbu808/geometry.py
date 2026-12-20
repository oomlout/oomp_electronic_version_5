"""Drawing-based KBU808 illustration, face upwards and leads to the left."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid KBU display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.02, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Rotated from the drawing: x points from the leads toward the top;
    # y follows its front-view left-to-right polarity order, - ~ ~ +.
    body = cq.Workplane('XY').box(19.3, 23.2, 6.55).translate((0, 0, 3.275))
    chamfer = (cq.Workplane('XY').polyline([(9.65,11.6), (5.65,11.6), (9.65,7.6)])
               .close().extrude(6.7))
    slot = cq.Workplane('XY').center(2.15, 0).slot2D(5.7, 3.8, 0).extrude(6.7)
    add('coating', body.cut(chamfer).cut(slot).val())
    for y in (-7.65, -2.55, 2.55, 7.65):
        pin = cq.Workplane('YZ').center(y, 3.275).circle(.625).extrude(19.1).translate((-28.65, 0, 0))
        add('termination', pin.val())

    def bar(x, y, length, width):
        add('pin_indicator', cq.Workplane('XY').box(length, width, .002)
            .translate((x, y, 6.551)).val())
    bar(-7.3, -7.65, .16, 1.0)
    bar(-7.3, 7.65, .16, 1.0)
    bar(-7.3, 7.65, 1.0, .16)
    for y in (-2.55, 2.55):
        # A small AC sign, approximated by three sloping strokes.
        for dx, dy, angle in ((-.05,-.28,28), (.05,0,-28),(-.05,.28,28)):
            solid = cq.Workplane('XY').box(.14, .32, .002).val()
            add('pin_indicator', solid.rotate((0,0,0),(0,0,1),angle)
                .translate((-7.3+dx,y+dy,6.551)))

    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper-lower, [38.3, 23.2, 6.552], atol=.001):
        raise ValueError(f'Unexpected GBU envelope: {upper-lower}')
    return dict(groups), lower, upper, {'drawing_based': 1}
