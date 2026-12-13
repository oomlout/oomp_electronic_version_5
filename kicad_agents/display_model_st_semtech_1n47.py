"""Illustrative untrimmed axial glass DO-41 envelope for ST Semtech 1N47xxA.

Dimensions are choices within the limits of the reviewed family drawing, not
measurements of a specific sample. This geometry is for display, not PCB CAD.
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

    # Straight leads are left at the drawing's 25.4 mm minimum, rather than
    # representing the bent or trimmed leads of a mounted footprint.
    def cylinder(x, length, radius):
        return cq.Workplane('YZ', origin=(x, 0, 1.3)).circle(radius).extrude(length).val()

    add('coating', cylinder(-2.0, 4.0, 1.3))
    add('termination', cylinder(-27.4, 25.4, .325))
    add('termination', cylinder(2.0, 25.4, .325))
    # Separate thin surface sleeve enables a black cathode band material.
    band = cylinder(-1.73, .32, 1.301).cut(cylinder(-1.731, .322, 1.299))
    add('pin_indicator', band)
    vertices = np.asarray([v for group in groups.values() for v in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [54.8, 2.602, 2.602], atol=.005):
        raise ValueError('Unexpected 1N47xxA display envelope')
    return dict(groups), lower, upper, {'drawing_based': 1}
