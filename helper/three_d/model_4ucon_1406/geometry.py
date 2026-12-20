"""Drawing-based 4UCON 1406 screw terminal display geometry.

The envelope, pitch, lead projection and wire-entry diameter follow the 4UCON
drawing. The mould details, screw heads and wire protectors are illustrative.
"""
from collections import defaultdict


def build(positions):
    import cadquery as cq
    import numpy as np

    if positions not in range(4, 9):
        raise ValueError('4UCON 1406 supports the reviewed 4–8 position drawings')

    pitch = 5.0
    half_width = positions * pitch / 2
    start = -(positions - 1) * pitch / 2
    profile = [(-3.8, 0), (3.8, 0), (3.8, 8.1), (2.7, 10.0),
               (-2.65, 10.0), (-3.8, 7.75)]
    body = cq.Workplane('YZ').polyline(profile).close().extrude(half_width, both=True)

    def box(dx, dy, dz, x, y, z):
        return cq.Workplane('XY').box(dx, dy, dz).translate((x, y, z))

    body = body.union(box(.55, 1.05, 1.35, -half_width - .225, 2.45, 4.1))
    body = body.union(box(.55, 1.05, 1.35, half_width + .225, -2.45, 4.1))
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, workplane):
        group = groups[role]
        for solid in workplane.solids().vals():
            if not solid.isValid():
                raise ValueError('Invalid 4UCON terminal-block solid')
            for face in solid.Faces():
                vertices, triangles = face.tessellate(.035, .09)
                offset = len(group['vertices'])
                group['vertices'].extend(vertex.toTuple() for vertex in vertices)
                group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
                group['triangles'].extend(tuple(offset + index for index in triangle) for triangle in triangles)

    for index in range(positions):
        x = start + pitch * index
        screw_opening = cq.Workplane('XY').center(x, .15).circle(1.8).extrude(2.35).translate((0, 0, 7.7))
        wire_opening = cq.Workplane('XZ').center(x, 3.55).circle(1.5).extrude(3.9)
        rim = box(3.65, .45, 4.8, x, -3.77, 3.6)
        body = body.cut(screw_opening).cut(rim).cut(wire_opening)
        if index < positions - 1:
            body = body.cut(box(.28, 3.55, .2, x + pitch / 2, .15, 10))

        screw = cq.Workplane('XY').center(x, .15).circle(1.47).extrude(.58).translate((0, 0, 8.45))
        screw = screw.cut(box(2.31, .48, .33, x, .15, 9.0)).cut(box(.48, 2.31, .33, x, .15, 9.0))
        pin = cq.Workplane('XY').center(x, -.4).circle(.5).extrude(-3.5)
        protector = box(2.72, .28, .44, x, -1.6, 4.08)
        add('termination', screw)
        add('termination', pin)
        add('termination', protector)

    add('coating', body)
    vertices = np.asarray([vertex for group in groups.values() for vertex in group['vertices']])
    return dict(groups), vertices.min(axis=0), vertices.max(axis=0), {'procedural': 1}
