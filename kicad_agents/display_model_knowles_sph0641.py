"""Unregistered Knowles SPH0641LM4H-1 model based on datasheet pp. 8–9.

The 3.50 x 2.65 x 0.98 mm body, four rectangular pads, plated ring and
0.325 mm bottom port follow the mechanical drawing. The top pin-one mark
is below-left of upright marking as shown on p. 9. Pad thickness, surface
finish, cavity depth and the pin mark diameter are illustrative. Display
only; the underside-to-mark orientation requires separate visual review.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid SPH0641 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Mirror the bottom view into the p. 9 top-mark view: the pin-one pad
    # sits beneath the dot at negative X, and the acoustic ring at positive X.
    port_x = 1.75 - 1.04
    base = cq.Workplane('XY').box(3.5, 2.65, .307).translate((0, 0, .1535))
    bore = cq.Workplane('XY').circle(.1625).extrude(.32).translate((port_x, 0, -.005))
    add('ceramic', base.cut(bore).val())
    cap = (cq.Workplane('XY').box(3.1, 2.25, .673)
           .edges('|Z').fillet(.25).edges('>Z').fillet(.10)
           .translate((0, 0, .6435)))
    add('coating', cap.val())
    for x, y in ((-1.36, -.8375), (-1.36, .8375), (-.54, -.8375), (-.54, .8375)):
        add('termination', cq.Workplane('XY').box(.522, .725, .006).translate((x, y, -.003)).val())
    ring = (cq.Workplane('XY').circle(.8125).circle(.5125).extrude(.006)
            .translate((port_x, 0, -.006)))
    add('termination', ring.val())
    add('pin_indicator', cq.Workplane('XY').circle(.065).extrude(.002).translate((-1.30, -.80, .98)).val())
    return dict(groups), np.array([-1.75, -1.325, -.006]), np.array([1.75, 1.325, .982]), {'drawing_based': 1}
