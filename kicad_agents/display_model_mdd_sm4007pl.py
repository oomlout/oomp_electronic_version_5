"""Drawing-based SM4007PL display geometry, using range midpoints in mm."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid SM4007PL display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.004, .08)
            g = groups[role]
            offset = len(g['vertices'])
            g['vertices'].extend(v.toTuple() for v in vertices)
            g['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            g['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('coating', cq.Workplane('XY').box(2.75, 1.8, 1.123)
        .translate((0, 0, 1.123 / 2)).val())
    for x in (-1.5375, 1.5375):
        add('termination', cq.Workplane('XY').box(.65, 1.0, .15)
            .translate((x, 0, .075)).val())
    add('pin_indicator', cq.Workplane('XY').box(.22, 1.8, .002)
        .translate((-1.02, 0, 1.124)).val())
    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper-lower, [3.725, 1.8, 1.125], atol=.003):
        raise ValueError('Unexpected SM4007PL dimensions')
    return dict(groups), lower, upper, {'drawing_based': 1}
