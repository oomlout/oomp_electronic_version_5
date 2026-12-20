"""Drawing-based XINGLIGHT XL-2012UBC 0805 LED display geometry."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 0805 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(1.0, 1.25, .28).translate((0, 0, .14)).val())
    for x in (-.75, .75):
        end = cq.Workplane('XY').box(.5, 1.25, .28).translate((x, 0, .14))
        cutter = cq.Workplane('XY').center(-1.0 if x < 0 else 1.0, 0).circle(.25).extrude(.3)
        add('termination', end.cut(cutter).val())
    add('termination', cq.Workplane('XY').box(.22, .22, .006).translate((0, 0, .283)).val())
    add('coating', cq.Workplane('XY').box(1.2, 1.25, .52).translate((0, 0, .54)).val())
    for points in ([(-.99, -.61), (-.62, -.61), (-.62, -.35)],
                   [(-.99, .61), (-.62, .61), (-.62, .35)]):
        add('pin_indicator', cq.Workplane('XY').workplane(offset=.28).polyline(points).close().extrude(.002).val())
    add('pin_indicator', cq.Workplane('XY').workplane(offset=-.0001).polyline([(-.16, 0), (.22, -.25), (.22, .25)]).close().extrude(.0001).val())
    return dict(groups), np.array([-1., -.625, 0.]), np.array([1., .625, .8]), {'drawing_based': 1}
