"""Drawing-based JST PH SM4 side-entry display geometry.

The envelope, signal pitch, anchor locations and circuit-one recess follow the
JST drawing and KiCad footprint. Interior and terminal details are illustrative.
"""
from collections import defaultdict


def build(positions):
    import cadquery as cq
    import numpy as np

    if positions not in range(2, 15):
        raise ValueError('JST PH SM4 side-entry supports 2 to 14 catalogue positions')
    pitch = 2.0
    span = pitch * (positions - 1)
    width = 2 * positions + 3.9
    # The mating face is at negative Y and the rear solder feet point along Y.
    profile = [(-4.4, 0), (1.6, 0), (1.6, 2.9), (.55, 3.65),
               (.55, 5.5), (-4.4, 5.5)]
    housing = cq.Workplane('YZ').polyline(profile).close().extrude(width / 2, both=True)

    def box(x0, x1, y0, y1, z0, z1):
        return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0).translate(
            ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))

    housing = housing.cut(box(-span / 2 - .85, span / 2 + .85, -4.41, -.2, .8, 4.65))
    pin_one_x = -span / 2
    housing = housing.cut(box(pin_one_x - .34, pin_one_x + .34, -4.41, -3.6, 5.25, 5.51))
    for index in range(positions - 1):
        x = pin_one_x + 1 + index * pitch
        housing = housing.union(box(x - .16, x + .16, -3.8, -.2, .8, 3.95))

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, workplane):
        group = groups[role]
        for face in workplane.faces().vals():
            vertices, triangles = face.tessellate(.01, .1)
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + index for index in triangle) for triangle in triangles)

    for side in (-1, 1):
        x = side * (span / 2 + 2.35)
        anchor = box(x - .53, x + .53, -4.14, -1.66, 0, .26)
        housing = housing.cut(anchor)
        add('termination', anchor)
    add('coating', housing)

    for index in range(positions):
        x = pin_one_x + pitch * index
        post = box(x - .225, x + .225, -3.5, .55, 2.25, 2.70)
        foot = box(x - .30, x + .30, 1.58, 4.2, 0, .18)
        add('termination', post)
        add('termination', foot)

    vertices = np.asarray([vertex for group in groups.values() for vertex in group['vertices']])
    return dict(groups), vertices.min(axis=0), vertices.max(axis=0), {'procedural': 1}
