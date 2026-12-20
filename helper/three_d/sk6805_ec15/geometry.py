"""Simplified OPSCO SK6805-EC15, manufacturer datasheet pages 3-4."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid SK6805-EC15 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)
    # Four corner pads and dark substrate; V-shaped orientation mark on underside.
    add('ceramic', cq.Workplane('XY').box(1.5, 1.5, .12).translate((0, 0, .07)).val())
    for x in (-.5, .5):
        for y in (-.5, .5):
            add('termination', cq.Workplane('XY').box(.5, .5, .02).translate((x, y, .01)).val())
    add('pin_indicator', cq.Workplane('XY').polyline([(-.6,.24),(-.4,.24),(-.5,.08)]).close().extrude(.004).val())
    add('pin_indicator', cq.Workplane('XY').box(.35, .42, .025).translate((-.33, 0, .145)).val())
    for y in (-.45, 0, .45):
        add('termination', cq.Workplane('XY').box(.22, .22, .02).translate((.34, y, .14)).val())
    add('coating', cq.Workplane('XY').box(1.5, 1.5, .52).translate((0, 0, .39)).val())
    return dict(groups), np.array([-.75, -.75, 0.]), np.array([.75, .75, .65]), {'drawing_based': 1}
