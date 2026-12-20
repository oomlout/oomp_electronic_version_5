"""Illustrative 1 mm Xinglight addressable LED, based on distributor photos."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid LED solid')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.002, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    def box(role, size, center):
        add(role, cq.Workplane('XY').box(*size).translate(center).val())

    # Envelope from listing; details and exact top-to-bottom orientation inferred.
    box('ceramic', (1, 1, .20), (0, 0, .13))
    box('coating', (1, 1, .57), (0, 0, .515))
    for x in (-.365, .365):
        for y in (-.365, .365):
            box('termination', (.27, .27, .03), (x, y, .015))
    # Four contacts and green triangle are visible in the underside photo.
    triangle = cq.Workplane('XY').polyline([(-.24, -.18), (-.08, -.18), (-.16, -.34)]).close().extrude(.004).translate((0, 0, .026))
    add('pin_indicator', triangle.val())
    # The internal metal and die are only visual approximations.
    for x in (-.24, .24):
        box('termination', (.19, .36, .025), (x, 0, .244))
    return dict(groups), np.array([-.5, -.5, 0.]), np.array([.5, .5, .8]), {'photo_informed': 1}
