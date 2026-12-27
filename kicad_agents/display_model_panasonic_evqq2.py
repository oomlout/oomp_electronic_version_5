"""Display-only EVQQ2K02W switch approximation, based on Panasonic drawing p. 3.

The 6.5 x 6.0 mm body, 2.5 mm overall height, white 3 mm actuator and
four terminal positions follow the drawing. Cover seams, contact contours,
internal construction and material finishes are illustrative. This is not a
footprint or a fabrication model.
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

    # The metal cover and dark base form the 1.8 mm body. The circular
    # clearance and raised white push plate are visible in the drawing.
    base = cq.Workplane('XY').box(6.3, 5.8, 1.5).translate((0, 0, .75))
    add('ceramic', base.val())
    cover = cq.Workplane('XY').box(6.5, 6.0, .3).translate((0, 0, 1.65))
    hole = cq.Workplane('XY').circle(1.9).extrude(.5).translate((0, 0, 1.4))
    add('coating', cover.cut(hole).val())
    push = cq.Workplane('XY').circle(1.5).extrude(1.0).translate((0, 0, 1.5))
    add('pin_indicator', push.val())
    # Four J-bent terminals: contact pitch is 4 mm across the rows. The
    # detailed bends are illustrative; the drawing gives 6.6 mm reference span.
    for x in (-2.9, 2.9):
        for y in (-2., 2.):
            pad = cq.Workplane('XY').box(.8, 1., .18).translate((x, y, .09))
            # Expose the upright contact at the outer edge of the case; a
            # fully embedded leg disappears in both display views.
            leg = cq.Workplane('XY').box(.18, 1., .75).translate((3.21 if x > 0 else -3.21, y, .375))
            add('termination', pad.union(leg).val())
    return dict(groups), np.array([-3.3, -3., 0.]), np.array([3.3, 3., 2.5]), {'procedural': 1}
