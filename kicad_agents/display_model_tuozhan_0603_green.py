"""Drawing-based TUOZHAN F.0603.00025/P2-0603G1TS2-06T-002 LED."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 0603 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(.8, .8, .28).translate((0, 0, .14)).val())
    for x in (-.6, .6):
        add('termination', cq.Workplane('XY').box(.4, .8, .28).translate((x, 0, .14)).val())
    add('termination', cq.Workplane('XY').box(.2, .2, .01).translate((0, 0, .285)).val())
    add('coating', cq.Workplane('XY').box(1.1, .8, .32).translate((0, 0, .44)).val())
    # The top drawing shows two green patches on the cathode terminal.
    for y in (-.28, .28):
        add('pin_indicator', cq.Workplane('XY').box(.39, .22, .002).translate((.605, y, .281)).val())
    # The underside symbol is a green bar with a semicircular protrusion.
    mark = cq.Workplane('XY').box(.3, .8, .0001).translate((.15, 0, -.00005))
    mark = mark.union(cq.Workplane('XY').circle(.2).extrude(.0001).translate((0, 0, -.0001)))
    add('pin_indicator', mark.val())
    return dict(groups), np.array([-.8, -.4, -.0001]), np.array([.8, .4, .6]), {'drawing_based': 1}
