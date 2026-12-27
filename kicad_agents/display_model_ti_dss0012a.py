"""Display-only TI DSS0012A WSON outline, from DRV8835 datasheet p. 16.

Nominal 2 x 3 x 0.8 mm, twelve 0.30 x 0.25 mm terminals on
0.5 mm pitch, and a nominal 0.9 x 2.0 mm exposed pad. Finish, pad
contour, index size and mould details are illustrative; not fabrication CAD.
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

    # Body edge bevel and pin-one indicator are illustrative, keeping nominal
    # outside dimensions and the index in the manufacturer's index area.
    body = cq.Workplane('XY').box(2.0, 3.0, .749).translate((0, 0, .4245)).val()
    add('coating', body)
    for side in (-1, 1):
        for y in (-1.25, -.75, -.25, .25, .75, 1.25):
            pad = cq.Workplane('XY').box(.3, .25, .05).translate((side * .85, y, .025)).val()
            add('termination', pad)
    thermal = cq.Workplane('XY').box(.9, 2.0, .05).translate((0, 0, .025)).val()
    add('termination', thermal)
    indicator = cq.Workplane('XY').circle(.075).extrude(.001).translate((-.7, 1.25, .799)).val()
    add('pin_indicator', indicator)
    return dict(groups), np.array([-1., -1.5, 0.]), np.array([1., 1.5, .8]), {'procedural': 1}
