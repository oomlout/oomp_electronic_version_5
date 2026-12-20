"""Drawing-based Everlight HIR204C infrared LED, unpowered and clear."""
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

    # Flat flange on the short cathode (+X); clear lens and full straight leads.
    flange = cq.Workplane('XY').circle(2.0).extrude(1.0)
    flange = flange.cut(cq.Workplane('XY').box(2.0, 5.0, 1.2).translate((2.7, 0, .5)))
    tube = cq.Workplane('XY').circle(1.5).extrude(2.7).translate((0, 0, 1.0))
    dome = cq.Workplane('XY').sphere(1.5).translate((0, 0, 3.7))
    add('coating', flange.union(tube).union(dome).val())
    add('termination', cq.Workplane('XY').box(.5, .5, 26.4).translate((-1.27, 0, -13.2)).val())
    add('termination', cq.Workplane('XY').box(.5, .5, 25.4).translate((1.27, 0, -12.7)).val())
    # Illustrative lead frames; the drawing does not specify interior details.
    for x in (-1.27, 1.27):
        add('termination', cq.Workplane('XY').box(.4, .4, 2.5).translate((x, 0, 1.25)).val())
    add('termination', cq.Workplane('XY').box(1.0, .4, .4).translate((.97, 0, 2.3)).val())
    return dict(groups), np.array([-2., -2., -26.4]), np.array([1.7, 2., 5.2]), {'drawing_based': 1}
