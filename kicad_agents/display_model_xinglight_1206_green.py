"""Drawing-based XINGLIGHT XL-3216UGC-FB 1206 LED display geometry."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 1206 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(1.84, 1.6, .28).translate((0, 0, .14)).val())
    for x in (-1.26, 1.26):
        end = cq.Workplane('XY').box(.68, 1.6, .28).translate((x, 0, .14))
        cutter = cq.Workplane('XY').center(-1.6 if x < 0 else 1.6, 0).circle(.42).extrude(.3)
        add('termination', end.cut(cutter).val())
    add('termination', cq.Workplane('XY').box(.34, .34, .006).translate((0, 0, .283)).val())
    add('coating', cq.Workplane('XY').box(1.86, 1.6, .52).translate((0, 0, .54)).val())
    for points in ([(-1.58, -.78), (-1.04, -.78), (-1.04, -.38)],
                   [(-1.58, .78), (-1.04, .78), (-1.04, .38)]):
        add('pin_indicator', cq.Workplane('XY').workplane(offset=.28).polyline(points).close().extrude(.002).val())
    add('pin_indicator', cq.Workplane('XY').workplane(offset=-.0001).polyline([(-.2, 0), (.3, -.32), (.3, .32)]).close().extrude(.0001).val())
    return dict(groups), np.array([-1.6, -.8, 0.]), np.array([1.6, .8, .8]), {'drawing_based': 1}
