"""Dimensioned display illustration of NationStar NCD0805R1."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid LED display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(1.2, 1.2, .6).translate((0, 0, .3)).val())
    for x in (-.8, .8):
        add('termination', cq.Workplane('XY').box(.4, 1.2, .6).translate((x, 0, .3)).val())
    # The side elevation specifies 1.4 mm at the lens base, 1.2 mm at its top.
    lens = (cq.Workplane('XY').workplane(offset=.6).rect(1.4, 1.2)
            .workplane(offset=.5).rect(1.2, 1.2).loft(combine=True).val())
    add('coating', lens)
    # The size and exact print contour are illustrative; both marks are at K.
    for y in (-.5, .5):
        add('pin_indicator', cq.Workplane('XY').box(.16, .14, .002)
            .translate((-.78, y, .601)).val())
    vertices = np.asarray([vertex for group in groups.values() for vertex in group['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper - lower, [2., 1.2, 1.1], atol=.003):
        raise ValueError('LED display geometry has unexpected bounds')
    return dict(groups), lower, upper, {'drawing_based': 1}
