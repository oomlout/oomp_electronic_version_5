"""Drawing-based, simplified KENTO KT-0805B display geometry."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid KENTO KT-0805B geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    def notched(solid):
        for x in (-1., 1.):
            solid = solid.cut(cq.Workplane('XY').circle(.16).extrude(1.).translate((x, 0, -.05)))
        return solid.val()

    add('ceramic', notched(cq.Workplane('XY').box(2., 1.25, .26).translate((0, 0, .15))))
    for x in (-.8, .8):
        add('termination', notched(cq.Workplane('XY').box(.4, 1.25, .02).translate((x, 0, .01))))
    add('termination', cq.Workplane('XY').box(.25, .25, .01).translate((0, 0, .286)).val())
    add('coating', cq.Workplane('XY').box(1.2, 1.25, .57).translate((0, 0, .565)).val())
    add('pin_indicator', cq.Workplane('XY').box(.2, .2, .002).translate((-.9, -.525, .281)).val())
    points = [(-.22, -.18), (-.22, .18), (.06, 0)]
    add('pin_indicator', cq.Workplane('XY').polyline(points).close().extrude(.002).translate((0, 0, -.002)).val())
    return dict(groups), np.array([-1., -.625, -.002]), np.array([1., .625, .85]), {'drawing_based': 1}
