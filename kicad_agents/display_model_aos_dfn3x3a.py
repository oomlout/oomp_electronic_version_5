"""Display-only AOS DFN3x3A_8L_EP1_P for AON7401.

Nominal body and terminal pitch follow AOS drawing PO-00047, version I.
The bottom pad has a connected drain and four contacts; pad edge contours,
mould radii and pin-one dot diameter are illustrative. Not fabrication CAD.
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
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Rounded mould body, four individual pads opposite a connected drain.
    body = (cq.Workplane('XY').box(3., 3., .75)
            .edges('|Z').fillet(.08).translate((0, 0, .425)).val())
    add('coating', body)
    for x in (-.975, -.325, .325, .975):
        contact = cq.Workplane('XY').box(.30, .40, .05).translate((x, -1.4, .025)).val()
        add('termination', contact)
    drain = cq.Workplane('XY').box(2.35, 1.75, .05).translate((0, .225, .025))
    for x in (-.975, -.325, .325, .975):
        tab = cq.Workplane('XY').box(.30, .50, .05).translate((x, 1.35, .025))
        drain = drain.union(tab)
    for x in (-1.3875, 1.3875):
        side = cq.Workplane('XY').box(.425, .33, .05).translate((x, .225, .025))
        drain = drain.union(side)
    add('termination', drain.val())
    indicator = cq.Workplane('XY').circle(.075).extrude(.001).translate((-1.18, -1.18, .8)).val()
    add('pin_indicator', indicator)
    return dict(groups), np.array([-1.6, -1.6, 0.]), np.array([1.6, 1.6, .801]), {'procedural': 1}
