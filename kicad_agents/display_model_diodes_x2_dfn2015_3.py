"""Display-only X2-DFN2015-3 package for DMG3415UFY4Q.

Diodes Incorporated DS38608 pp. 1 and 5: nominal body 2.0 x 1.5 mm,
0.40 mm maximum height, two 0.25 x 0.30 mm terminals and a large drain
pad. Pad contours, body finish, index diameter and vertical construction
are illustrative. This model is not intended for fabrication.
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

    body = cq.Workplane('XY').box(2.0, 1.5, .38).translate((0, 0, .21))
    # Cut a shallow seat so that the flush index and body do not occupy the
    # same top surface (which causes striped, unstable rendering).
    index_seat = cq.Workplane('XY').circle(.065).extrude(.002).translate((-.72, .55, .399))
    add('coating', body.cut(index_seat).val())
    for y in (-.5, .5):
        add('termination', cq.Workplane('XY').box(.3, .25, .02).translate((-.85, y, .01)).val())
    # The manufacturer drawing shows a broad drain connected to an edge tab.
    add('termination', cq.Workplane('XY').box(.8, 1.1, .02).translate((.15, 0, .01)).val())
    add('termination', cq.Workplane('XY').box(.45, .25, .02).translate((.775, 0, .01)).val())
    # With the index at the upper left, the two small terminals are on the
    # left; this is the upright 34P orientation shown on p. 1.
    add('pin_indicator', cq.Workplane('XY').circle(.065).extrude(.001).translate((-.72, .55, .399)).val())
    return dict(groups), np.array([-1., -.75, 0.]), np.array([1., .75, .4]), {'procedural': 1}
