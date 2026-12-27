"""Unregistered ICS-43434 display model, based on datasheet p. 19.

Nominal 3.50 x 2.65 x 0.98 mm envelope, cap, underside acoustic aperture,
five signal pads, ring contact and pin-one mark follow figures 15 and 16.
Pin one is at +X,+Y as in the marking illustration. Internal detail, cap
finish, pad thickness, mark diameter and the cavity depth are illustrative.
This is a display illustration, not manufacturing CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid ICS-43434 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # The p. 15 mechanical view is turned to match the p. 16 marking view.
    # Port centre is 1.04 mm from the left end of this 3.50 mm package.
    port_x = -1.75 + 1.04
    base = cq.Workplane('XY').box(3.5, 2.65, .23).translate((0, 0, .115))
    bore = cq.Workplane('XY').circle(.1875).extrude(.24).translate((port_x, 0, -.005))
    add('ceramic', base.cut(bore).val())
    cap = (cq.Workplane('XY').box(3.2, 2.35, .75)
           .edges('|Z').fillet(.16).edges('>Z').fillet(.12)
           .translate((0, 0, .605)))
    add('coating', cap.val())
    # Five rectangular underside pads on three positions across the pin end.
    # The top row and the two pads below it follow the bottom view; metal
    # thickness and small offsets are illustrative.
    for x, y in ((1.36, -.95), (1.36, 0), (1.36, .95), (.56, -.95), (.56, .95)):
        pad = cq.Workplane('XY').box(.522, .60, .006).translate((x, y, -.003))
        add('termination', pad.val())
    ring = (cq.Workplane('XY').circle(.8125).circle(.5125).extrude(.006)
            .translate((port_x, 0, -.006)))
    add('termination', ring.val())
    dot = cq.Workplane('XY').circle(.065).extrude(.002).translate((1.34, .83, .98))
    add('pin_indicator', dot.val())
    return dict(groups), np.array([-1.75, -1.325, -.006]), np.array([1.75, 1.325, .982]), {'drawing_based': 1}
