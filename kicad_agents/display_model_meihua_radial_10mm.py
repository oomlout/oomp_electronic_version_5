"""Drawing-based MEIHUA MHL1003UBTC blue LED, unpowered and clear."""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid radial LED geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.012, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # Drawing shows a round flange and a shorter cathode at positive X.
    flange = cq.Workplane('XY').circle(5.5).extrude(2.)
    tube = cq.Workplane('XY').circle(5.).extrude(6.5).translate((0, 0, 2.))
    dome = cq.Workplane('XY').sphere(5.).translate((0, 0, 8.5))
    add('coating', flange.union(tube).union(dome).val())
    add('termination', cq.Workplane('XY').box(.5, .5, 26.9).translate((-1.27, 0, -13.45)).val())
    add('termination', cq.Workplane('XY').box(.5, .5, 25.4).translate((1.27, 0, -12.7)).val())
    # Interior metal is representative; the manufacturer gives no internal dimensions.
    for x in (-1.27, 1.27):
        add('termination', cq.Workplane('XY').box(.5, .5, 4.).translate((x, 0, 2.)).val())
    add('termination', cq.Workplane('XY').box(1.3, .5, .55).translate((.87, 0, 3.72)).val())
    return dict(groups), np.array([-5.5, -5.5, -26.9]), np.array([5.5, 5.5, 13.5]), {'drawing_based': 1}
