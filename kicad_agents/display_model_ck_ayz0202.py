"""Display-only AYZ0202AGRL approximation from C&K AYZ drawing p. 2.

The 7.2 x 3.5 mm body, 1.5 mm body height, 1 mm actuator projection,
six terminals and two locating pegs follow the drawing. Lead bends, cover
seams, slider position and finishes are illustrative, not fabrication CAD.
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

    # Mounting plane is z=0; locating pegs extend below it.
    body = cq.Workplane('XY').box(7.2, 3.5, 1.35).translate((0, 0, .675))
    add('ceramic', body.val())
    top = cq.Workplane('XY').box(7.2, 3.5, .15).translate((0, 0, 1.425))
    opening = cq.Workplane('XY').box(3.7, 1.3, .3).translate((0, 0, 1.425))
    add('coating', top.cut(opening).val())
    # Fixed to one of the two positions, with the drawing's 1.5 mm width.
    actuator = cq.Workplane('XY').box(1.5, 1.2, 1.15).translate((-.75, 0, 1.925))
    add('pin_indicator', actuator.val())
    for x in (-2.5, 0., 2.5):
        for y in (-2.375, 2.375):
            pad = cq.Workplane('XY').box(.5, 1.25, .2).translate((x, y, .1))
            add('termination', pad.val())
    for x in (-1.5, 1.5):
        peg = cq.Workplane('XY').circle(.4).extrude(.5).translate((x, 0, -.5))
        add('ceramic', peg.val())
    return dict(groups), np.array([-3.6, -3., -.5]), np.array([3.6, 3., 2.5]), {'procedural': 1}
