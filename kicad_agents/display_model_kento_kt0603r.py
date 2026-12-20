"""Approximate display geometry from KENTO 0603-0.6 red specification p. 2.

Dimensions are in millimetres. The transparent lens, base, contacts and green
cathode indication are simplified; the die and bond wires are not specified.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid KENTO display geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    # 1.60 x .80 base with .28 profile; terminal metal is on the underside.
    add('ceramic', cq.Workplane('XY').box(1.6, .8, .26).translate((0, 0, .15)).val())
    for x in (-.65, .65):
        add('termination', cq.Workplane('XY').box(.30, .8, .02).translate((x, 0, .01)).val())
    # The dashed central square in the plan indicates an internal feature;
    # a simple metallic pad represents it without inventing a bond wire.
    add('termination', cq.Workplane('XY').box(.25, .25, .01).translate((0, 0, .286)).val())
    # Planar 1 mm long clear colloid, rising to the .60 maximum height.
    add('coating', cq.Workplane('XY').box(1.0, .8, .32).translate((0, 0, .44)).val())
    # Drawing's green upper corner identifies terminal 2, the cathode.
    add('pin_indicator', cq.Workplane('XY').box(.18, .18, .002).translate((-.71, -.31, .281)).val())
    return dict(groups), np.array([-.8, -.4, 0.]), np.array([.8, .4, .6]), {'drawing_based': 1}
