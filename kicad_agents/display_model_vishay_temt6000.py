"""Unregistered TEMT6000X01 display model from Vishay 81579 pp. 1 and 4.

Despite the optical 1206 name, the drawn envelope is 4 x 2 x 1.05 mm. The
emitter end has split contacts; the collector end has one. The lens and die
are drawing-based approximations; exact internal geometry and colours are
not established. This is display-only and is not manufacturing CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid TEMT6000 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Drawing top view: emitter (-X) is split, collector (+X) is single.
    add('ceramic', cq.Workplane('XY').box(4., 2., .45).translate((0, 0, .225)).val())
    for y in (-.60, .60):
        add('termination', cq.Workplane('XY').box(.75, .8, .01).translate((-1.625, y, -.005)).val())
    add('termination', cq.Workplane('XY').box(.75, 1., .01).translate((1.625, 0, -.005)).val())
    # Internal die and wires are stylised because detailed dimensions are absent.
    add('termination', cq.Workplane('XY').box(.65, .55, .02).translate((0, 0, .46)).val())
    # Nominal top-view length 2.4 mm. Seven-degree wall draft in drawing.
    lens = (cq.Workplane('XY').workplane(offset=.45).rect(2.55, 2.0)
            .workplane(offset=.60).rect(2.40, 1.85).loft(combine=True))
    add('coating', lens.val())
    return dict(groups), np.array([-2., -1., -.01]), np.array([2., 1., 1.05]), {'drawing_based': 1}
