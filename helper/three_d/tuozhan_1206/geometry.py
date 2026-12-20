"""Drawing-based TUOZHAN P2-1206RTCS2-0.9T-F LED display geometry."""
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
    add('ceramic', cq.Workplane('XY').box(1.8, 1.6, .3).translate((0, 0, .15)).val())
    for x in (-1.25, 1.25):
        add('termination', cq.Workplane('XY').box(.7, 1.6, .3).translate((x, 0, .15)).val())
    add('termination', cq.Workplane('XY').box(.34, .34, .01).translate((0, 0, .305)).val())
    add('coating', cq.Workplane('XY').box(1.8, 1.6, .6).translate((0, 0, .6)).val())
    add('pin_indicator', cq.Workplane('XY').box(.14, .55, .002).translate((-.97, -.525, .301)).val())
    add('pin_indicator', cq.Workplane('XY').box(.15, 1.3, .0001).translate((-.35,0,-.00005)).val())
    add('pin_indicator', cq.Workplane('XY').box(.5, .32, .0001).translate((-.1,0,-.00005)).val())
    for group in groups.values():
        group['vertices'] = [(-x, -y, z) for x, y, z in group['vertices']]
        group['normals'] = [(-x, -y, z) for x, y, z in group['normals']]
    return dict(groups), np.array([-1.6, -.8, 0.]), np.array([1.6, .8, .9]), {'drawing_based': 1}
