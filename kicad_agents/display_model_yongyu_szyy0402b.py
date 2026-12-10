"""Simplified drawing-based Yongyu SZYY0402B display geometry."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid Yongyu 0402 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.001, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(.8, .5, .18).translate((0, 0, .09)).val())
    for x in (-.45, .45):
        pad = cq.Workplane('XY').box(.1, .5, .18).translate((x, 0, .09))
        if x > 0:
            notch = cq.Workplane('XY').circle(.035).extrude(.2).translate((.4, -.17, 0))
            pad = pad.cut(notch)
        add('termination', pad.val())
    add('termination', cq.Workplane('XY').box(.13, .13, .006).translate((0, 0, .183)).val())
    add('coating', cq.Workplane('XY').box(.8, .5, .22).translate((0, 0, .29)).val())
    # The green T is on the underside; its short stem points at the cathode.
    add('pin_indicator', cq.Workplane('XY').box(.15, .5, .0001).translate((0, 0, -.00005)).val())
    add('pin_indicator', cq.Workplane('XY').box(.15, .21, .0001).translate((.15, 0, -.00005)).val())
    return dict(groups), np.array([-.5, -.25, 0.]), np.array([.5, .25, .4]), {'drawing_based': 1}
