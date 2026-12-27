"""Display-only Grid-EYE approximation based on Panasonic AMG88 p. 3.

The overall envelope, offset square aperture, contact count and pitch follow
the drawing. Detailed lead contours, lens depth and materials are illustrative.
This is not a footprint or fabrication model.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    base = cq.Workplane('XY').box(11.6, 8.0, 1.5).translate((0, 0, .75))
    add('ceramic', base.val())
    lid = (cq.Workplane('XY').box(8.9, 5.3, 2.8)
           .edges('|Z').fillet(.3).translate((0, 0, 2.9)))
    aperture = cq.Workplane('XY').box(2.6, 2.6, .4).translate((2, 0, 4.2))
    lid = lid.cut(aperture)
    add('coating', lid.val())
    lens = cq.Workplane('XY').box(2.58, 2.58, .015).translate((2, 0, 4.006))
    add('pin_indicator', lens.val())
    # Four corner contacts and five inner contacts per side; the drawing does
    # not extend the 1.27 mm pitch across the full row.
    for y in (-3.75, 3.75):
        for x in (-5.45, -2.54, -1.27, 0, 1.27, 2.54, 5.45):
            add('termination', cq.Workplane('XY').box(.5, .5, .01).translate((x, y, .005)).val())
    return dict(groups), np.array([-5.8, -4., 0.]), np.array([5.8, 4., 4.3]), {'procedural': 1}
