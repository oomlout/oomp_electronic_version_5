"""Drawing-based display geometry for Everlight ALS-PT19-315C/L177/TR8.

Datasheet pp. 1–2 show the 1.7 x 0.8 x 0.6 mm part, clear lens,
green-painted top strips and the collector mark beneath the left terminal.
Internal die geometry, lens rounding and finish are illustrative. Not CAD for
manufacture. Coordinates follow the datasheet top view: collector at -X.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid ALS-PT19 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    add('ceramic', cq.Workplane('XY').box(1.7, .8, .10).translate((0, 0, .05)).val())
    for x in (-.70, .70):
        metal = cq.Workplane('XY').box(.30, .8, .018).translate((x, 0, .009))
        if x < 0:
            # The collector mark is an inward extension of the underside pad
            # in the datasheet bottom view; its exact dimensions are not given.
            tab = cq.Workplane('XY').box(.20, .30, .018).translate((-.50, 0, .009))
            metal = metal.union(tab)
        add('termination', metal.val())
        # Both narrow bands share the green-paint hatch in the top-view drawing.
        add('pin_indicator', cq.Workplane('XY').box(.12, .8, .002).translate((x, 0, .101)).val())
    # The manufacturer photo shows internal elements through the clear lens;
    # their dimensions and exact detail are not specified and remain schematic.
    add('termination', cq.Workplane('XY').box(.32, .25, .012).translate((0, 0, .107)).val())
    lens = (cq.Workplane('XY').box(1.2, .8, .49)
            .edges('|Y and >Z').fillet(.07).translate((0, 0, .355)))
    add('coating', lens.val())
    return dict(groups), np.array([-.85, -.4, 0.]), np.array([.85, .4, .6]), {'drawing_based': 1}
