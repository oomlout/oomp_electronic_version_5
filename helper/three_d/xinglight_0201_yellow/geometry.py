"""Drawing-based XINGLIGHT XL-0201UYC 0201 LED display geometry."""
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
    add('ceramic', cq.Workplane('XY').box(.65, .35, .18).translate((0, 0, .09)).val())
    for x in (-.245, .245):
        add('termination', cq.Workplane('XY').box(.16, .27, .01).translate((x, 0, .005)).val())
    add('termination', cq.Workplane('XY').box(.12, .08, .006).translate((0, 0, .183)).val())
    add('coating', cq.Workplane('XY').box(.65, .35, .22).translate((0, 0, .29)).val())
    # Underside green T symbol, cathode on the left.
    add('pin_indicator', cq.Workplane('XY').box(.045, .18, .0001).translate((.04, 0, -.00005)).val())
    add('pin_indicator', cq.Workplane('XY').box(.06, .045, .0001).translate((-.01, 0, -.00005)).val())
    return dict(groups), np.array([-.325, -.175, -.0001]), np.array([.325, .175, .4]), {'drawing_based': 1}
