"""Drawing-based XINGLIGHT XL-1005SURC 0402 LED display geometry."""
from collections import defaultdict

def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})
    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 0402 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.002, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)
    add('ceramic', cq.Workplane('XY').box(.6, .5, .18).translate((0, 0, .09)).val())
    for x in (-.4, .4):
        add('termination', cq.Workplane('XY').box(.2, .5, .18).translate((x, 0, .09)).val())
    add('termination', cq.Workplane('XY').box(.13, .13, .006).translate((0, 0, .183)).val())
    add('coating', cq.Workplane('XY').box(.6, .5, .22).translate((0, 0, .29)).val())
    add('pin_indicator', cq.Workplane('XY').box(.035, .5, .002).translate((-.32, 0, .181)).val())
    # Underside Y: two branches point towards the anode and the stem to cathode.
    for x, y, angle in ((.06, .055, -45), (.06, -.055, 45), (-.04, 0, 0)):
        add('pin_indicator', cq.Workplane('XY').box(.12, .018, .0001).rotate((0,0,0),(0,0,1),angle).translate((x,y,-.00005)).val())
    for group in groups.values():
        group['vertices'] = [(-x, -y, z) for x, y, z in group['vertices']]
        group['normals'] = [(-x, -y, z) for x, y, z in group['normals']]
    return dict(groups), np.array([-.5, -.25, 0.]), np.array([.5, .25, .4]), {'drawing_based': 1}
