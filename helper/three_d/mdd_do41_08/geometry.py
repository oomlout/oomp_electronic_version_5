"""Drawing-based MDD R3000/SR160 DO-41 illustration with formed display leads.

Body and lead diameters follow the MDD R2500--R5000 and SR120--SR1200 drawings. Leads are
trimmed and formed for display; the source drawing shows straight leads.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid 1N5819 display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.006, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # 4.6 mm body length, 2.4 mm diameter; axis X at height 1.5 mm.
    vec = cq.Vector
    add('coating', cq.Solid.makeCylinder(1.2, 4.6, vec(-2.3, 0, 1.5), vec(1, 0, 0)))
    # Raised pigment ring identifies the cathode; colour and width illustrative.
    add('pin_indicator', cq.Solid.makeCylinder(1.205, .5, vec(-1.95, 0, 1.5), vec(1, 0, 0)))
    # 0.80 mm wires, formed at 10.16 mm pitch. Spheres round the display bends.
    for sign in (-1, 1):
        add('termination', cq.Solid.makeCylinder(.4, 2.78, vec(sign * 2.3, 0, 1.5), vec(sign, 0, 0)))
        add('termination', cq.Solid.makeSphere(.4, vec(sign * 5.08, 0, 1.5)))
        add('termination', cq.Solid.makeCylinder(.4, 1.5, vec(sign * 5.08, 0, 0), vec(0, 0, 1)))
    return dict(groups), np.array([-5.48, -1.205, 0.]), np.array([5.48, 1.205, 2.705]), {'drawing_based': 1}
