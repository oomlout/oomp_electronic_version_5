"""Draft display-only AP63357 V-DFN3020-13 Type A package.

Diodes DS41949 rev 3-2 pp. 27-28 supplies nominal dimensions and
asymmetric terminal arrangement. Package-edge details, marker size and
surface finish are illustrative. This is not a footprint or fabrication CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid V-DFN3020-13 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            g = groups[role]
            offset = len(g['vertices'])
            g['vertices'].extend(v.toTuple() for v in vertices)
            g['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            g['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Z=0 is the seating plane; bottom-view drawing reflected in Y to place
    # pin 1 at lower left in the top view shown in the marking diagram.
    body = cq.Workplane('XY').box(3, 2, .78).edges('|Z').fillet(.035).translate((0, 0, .41))
    add('coating', body.val())
    add('pin_indicator', cq.Workplane('XY').circle(.065).extrude(.001).translate((-1.28, -.78, .8)).val())
    for y in (-.7, .7):
        # The three associated terminals are represented by one exposed land.
        add('termination', cq.Workplane('XY').box(1.4, .6, .02).translate((-.675, y, .01)).val())
    add('termination', cq.Workplane('XY').box(1.525, .3, .02).translate((-.7375, 0, .01)).val())
    for x in (.375, .825, 1.275):
        for y in (-.8, .8):
            add('termination', cq.Workplane('XY').box(.2, .4, .02).translate((x, y, .01)).val())
    return dict(groups), np.array([-1.5, -1., 0.]), np.array([1.5, 1., .801]), {'drawing_based': 1}
