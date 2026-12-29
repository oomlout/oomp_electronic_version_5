"""Illustrative KT-3528 family LED with the measured package envelope."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid LED display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.006, .08)
            g = groups[role]
            offset = len(g['vertices'])
            g['vertices'].extend(v.toTuple() for v in vertices)
            g['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            g['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Approximate the drawn corner cut and circular cavity; internal details
    # and terminal geometry are illustrative, while the envelope is nominal.
    outline = [(-1.6,-1.4),(1.1,-1.4),(1.6,-.9),(1.6,1.4),(-1.6,1.4)]
    body = cq.Workplane('XY').polyline(outline).close().extrude(1.88)
    body = body.faces('>Z').workplane().circle(1.12).cutBlind(-.5)
    add('ceramic', body.val())
    for x in (-1.675,1.675):
        add('termination', cq.Workplane('XY').box(.15,2.4,.24).translate((x,0,.12)).val())
    # Leave 0.01 mm between the glass and cavity floor to avoid coincident
    # faces in the transmitted view. Keep the lens top at 1.85 mm.
    add('coating', cq.Workplane('XY').workplane(offset=1.39).circle(1.10).extrude(.46).val())
    add('pin_indicator', cq.Workplane('XY').workplane(offset=1.878)
        .polyline([(1.10,-1.4),(1.60,-.9),(1.10,-.9)]).close().extrude(.002).val())
    vertices = np.asarray([v for g in groups.values() for v in g['vertices']])
    lower, upper = vertices.min(axis=0), vertices.max(axis=0)
    if not np.allclose(upper-lower, [3.5,2.8,1.88], atol=.003):
        raise ValueError('Unexpected package bounds')
    return dict(groups), lower, upper, {'drawing_based': 1}
