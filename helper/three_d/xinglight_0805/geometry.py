"""Drawing-based XINGLIGHT XL-2012SURC 0805 LED display geometry."""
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
    add('ceramic', cq.Workplane('XY').box(1., 1.25, .28).translate((0, 0, .14)).val())
    for x in (-.75, .75):
        add('termination', cq.Workplane('XY').box(.5, 1.25, .28).translate((x, 0, .14)).val())
    add('termination', cq.Workplane('XY').box(.28, .28, .01).translate((0, 0, .285)).val())
    add('coating', cq.Workplane('XY').box(1.2, 1.25, .52).translate((0, 0, .54)).val())
    for y in (-.54, .54):
        add('pin_indicator', cq.Workplane('XY').box(.21, .17, .002).translate((-.89, y, .281)).val())
    triangle = cq.Workplane('XY').polyline([(-.22,0),(.1,-.22),(.1,.22)]).close().extrude(.0001).translate((0,0,-.0001)).val()
    add('pin_indicator', triangle)
    for group in groups.values():
        group['vertices'] = [(-x, -y, z) for x, y, z in group['vertices']]
        group['normals'] = [(-x, -y, z) for x, y, z in group['normals']]
    return dict(groups), np.array([-1., -.625, 0.]), np.array([1., .625, .8]), {'drawing_based': 1}
