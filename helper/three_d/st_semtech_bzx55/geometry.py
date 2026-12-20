"""Illustrative untrimmed DO-35 glass envelope for Semtech BZX55C.

Dimensions are chosen within the family drawing's limits; they are not
measurements of a particular diode. This model is for display, not PCB CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid axial diode display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + i for i in triangle) for triangle in triangles)

    def cylinder(x, length, radius):
        return cq.Workplane('YZ', origin=(x, 0, .9)).circle(radius).extrude(length).val()

    # The drawing requires at least 27.5 mm of straight lead at either end.
    add('coating', cylinder(-1.8, 3.6, .9))
    add('termination', cylinder(-29.3, 27.5, .225))
    add('termination', cylinder(1.8, 27.5, .225))
    band = cylinder(-1.57, .28, .901).cut(cylinder(-1.571, .282, .899))
    add('pin_indicator', band)
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [58.6, 1.802, 1.802], atol=.005):
        raise ValueError('Unexpected BZX55C display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
