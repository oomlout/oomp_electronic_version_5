"""Unregistered display-only Bosch BMP280 model based on datasheet pp. 39, 41.

The 2.5 x 2.0 mm package, eight pads on 0.65 mm pitch and 0.30 mm vent follow
Bosch's dimensions.  The vent floor is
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
            # OCC can emit zero-area seam triangles at fillets; Mitsuba may
            # produce non-finite samples from them. Omit only degenerate faces.
            points = np.asarray([vertex.toTuple() for vertex in vertices])
            for tri in triangles:
                a, b, c = points[list(tri)]
                if np.linalg.norm(np.cross(b - a, c - a)) > 1e-10:
                    group['triangles'].append(tuple(offset + index for index in tri))

    # Bosch p. 39 is rotated 180 degrees to match the marking diagram on
    # p. 41: vent right of the upright type identifier. No top pin-one dot
    # is specified: the orientation mark is the vent itself.
    board = cq.Workplane('XY').box(2.5, 2.0, .13).translate((0, 0, .065))
    add('ceramic', board.val())
    cap = (cq.Workplane('XY').box(2.25, 1.75, .82)
           .edges('|Z').fillet(.10).edges('>Z').fillet(.16)
           .translate((0, 0, .54)))
    vent = cq.Workplane('XY').circle(.15).extrude(.31).translate((.425, -.175, .65))
    cap = cap.cut(vent)
    add('coating', cap.val())
    vent_floor = cq.Workplane('XY').circle(.148).extrude(.001).translate((.425, -.175, .651))
    add('pin_indicator', vent_floor.val())
    for y in (-.725, .725):
        for x in (-.975, -.325, .325, .975):
            pad = cq.Workplane('XY').box(.35, .35, .005).translate((x, y, -.0025))
            add('termination', pad.val())
    return dict(groups), np.array([-1.25, -1., -.005]), np.array([1.25, 1., .95]), {'procedural': 1}
