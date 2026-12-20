"""Simplified APA102-2020 RGB LED display geometry from datasheet page 2."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid APA102-2020 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Package substrate, contacts, and simplified visible internals (mm).
    add('ceramic', cq.Workplane('XY').box(2., 2., .18).translate((0, 0, .09)).val())
    for x in (-.78, .78):
        for y in (-.65, 0., .65):
            add('termination', cq.Workplane('XY').box(.44, .35, .02).translate((x, y, .01)).val())
    for y in (-.45, .45):
        add('termination', cq.Workplane('XY').box(.45, .55, .02).translate((0, y, .01)).val())
    add('pin_indicator', cq.Workplane('XY').box(.75, .75, .07).translate((.25, .20, .215)).val())
    for x in (-.67, -.43, -.19):
        add('termination', cq.Workplane('XY').box(.15, .15, .04).translate((x, -.37, .20)).val())
    add('coating', cq.Workplane('XY').box(2., 2., .72).translate((0, 0, .54)).val())
    return dict(groups), np.array([-1., -1., 0.]), np.array([1., 1., .9]), {'drawing_based': 1}
