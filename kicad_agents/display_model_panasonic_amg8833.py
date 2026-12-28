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
    contact_x = (-5.45, -2.54, -1.27, 0, 1.27, 2.54, 5.45)
    # Recess the shallow side metallisation into the body so it has no
    # coincident surface and stays inside the manufacturer's envelope.
    for sign in (-1, 1):
        for x in contact_x:
            pocket = cq.Workplane('XY').box(.5, .01, 1.5).translate((x, sign * 3.995, .75))
            base = base.cut(pocket)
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
        for x in contact_x:
            add('termination', cq.Workplane('XY').box(.5, .5, .01).translate((x, y, .005)).val())
            # The drawing also shows the contacts on the vertical base edge.
            # The metallisation thickness and detailed contour are illustrative.
            side_y = -3.995 if y < 0 else 3.995
            add('termination', cq.Workplane('XY').box(.5, .01, 1.5).translate((x, side_y, .75)).val())
    return dict(groups), np.array([-5.8, -4., 0.]), np.array([5.8, 4., 4.3]), {'procedural': 1}
