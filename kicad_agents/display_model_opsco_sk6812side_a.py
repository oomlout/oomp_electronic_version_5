"""Simplified OPSCO SK6812SIDE-A-012 side-emitting LED display geometry."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid OPSCO side LED display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Broad emitting face is 4 x 2 mm; package depth is 1.6 mm.
    add('ceramic', cq.Workplane('XY').box(4., 2., 1.6).translate((0, 0, .8)).val())
    points = [(-1.60, -.42), (-1.25, -.75), (1.25, -.75), (1.60, -.42),
              (1.60, .42), (1.25, .75), (-1.25, .75), (-1.60, .42)]
    add('coating', cq.Workplane('XY').polyline(points).close().extrude(.004).translate((0, 0, 1.6)).val())
    # Four contacts wrap the edge and underside; widths follow the drawing.
    for x, width in ((-1.53, .75), (-.51, .60), (.51, .35), (1.53, .65)):
        add('termination', cq.Workplane('XY').box(width, .02, .75).translate((x, -1.011, .375)).val())
        add('termination', cq.Workplane('XY').box(width, .75, .02).translate((x, -.635, .01)).val())
    return dict(groups), np.array([-2., -1.021, 0.]), np.array([2., 1., 1.604]), {'drawing_based': 1}
