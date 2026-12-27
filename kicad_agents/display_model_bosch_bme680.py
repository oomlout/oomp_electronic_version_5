"""Unregistered display-only Bosch BME680 model based on datasheet pp. 43, 45.

The 3.0 mm package, eight pads on 0.80 mm pitch and 0.35 mm vent follow
Bosch's dimensions.  The illustrative black pin-one mark and vent are
separate from the metallic cap.  Internal cavity depth and surface finish are
not specified. This prototype is not fabrication CAD or a published render.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + index for index in tri) for tri in triangles)

    # Top-view drawing is rotated 180 degrees: vent left, pin 1 lower right,
    # matching the mass-production marking diagram; the vent is upper-left. The board thickness is
    # the reference value in the drawing; nominal overall height is 0.93 mm.
    board = cq.Workplane('XY').box(3.0, 3.0, .13).translate((0, 0, .065))
    add('ceramic', board.val())
    cap = (cq.Workplane('XY').box(2.8, 2.8, .8)
           .edges('|Z').fillet(.12).edges('>Z').fillet(.20)
           .translate((0, 0, .53)))
    vent = cq.Workplane('XY').circle(.175).extrude(.31).translate((-.6, .6, .63))
    cap = cap.cut(vent)
    add('coating', cap.val())
    # Use dark floor well below the aperture; cavity details are illustrative.
    vent_floor = cq.Workplane('XY').circle(.173).extrude(.001).translate((-.6, .6, .631))
    pin_one = cq.Workplane('XY').circle(.075).extrude(.001).translate((1.05, -1.05, .93))
    add('pin_indicator', vent_floor.val())
    add('pin_indicator', pin_one.val())
    for y in (-1.2, 1.2):
        for x in (-1.2, -.4, .4, 1.2):
            pad = cq.Workplane('XY').box(.4, .4, .005).translate((x, y, -.0025))
            add('termination', pad.val())
    return dict(groups), np.array([-1.5, -1.5, -.005]), np.array([1.5, 1.5, .931]), {'procedural': 1}
