"""Drawing-based MEIHUA MHT126CRCT 0201 LED display geometry."""
from collections import defaultdict

def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 0201 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.002, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)
    add('ceramic', cq.Workplane('XY').box(.57, .32, .11).translate((0, 0, .065)).val())
    add('termination', cq.Workplane('XY').box(.18, .2, .01).translate((-.175, 0, .005)).val())
    terminal=cq.Workplane('XY').polyline([(.085,-.06),(.125,-.1),(.265,-.1),(.265,.1),(.085,.1)]).close().extrude(.01).val()
    add('termination', terminal)
    add('termination', cq.Workplane('XY').box(.12, .08, .006).translate((0, 0, .123)).val())
    add('coating', cq.Workplane('XY').box(.57, .32, .27).translate((0, 0, .255)).val())
    return dict(groups), np.array([-.285, -.16, 0.]), np.array([.285, .16, .39]), {'drawing_based': 1}
