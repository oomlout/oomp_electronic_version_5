"""Display approximation of the OPSCO SK6812MINI-E package."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid OPSCO LED geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.008, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Drawing top view: chamfer at ground corner, four external leads.
    body = cq.Workplane('XY').polyline([(-1.6,-1.4),(1.3,-1.4),(1.6,-1.1),
                                        (1.6,1.4),(-1.6,1.4)]).close().extrude(1.78)
    cavity = cq.Workplane('XY').circle(1.12).extrude(.72).translate((0,0,1.06))
    add('ceramic', body.cut(cavity).val())
    # Thin clear cover inside the cavity; inner chips are illustrative.
    add('coating', cq.Workplane('XY').circle(1.115).extrude(.12).translate((0,0,1.64)).val())
    for x in (-2.27, 2.27):
        for y in (-.75, .75):
            add('termination', cq.Workplane('XY').box(1.34,.68,.10).translate((x,y,.89)).val())
    add('pin_indicator', cq.Workplane('XY').box(.42,.42,.08).translate((.35,0,1.10)).val())
    return dict(groups), np.array([-2.94,-1.4,0.]), np.array([2.94,1.4,1.78]), {'drawing_based': 1}
