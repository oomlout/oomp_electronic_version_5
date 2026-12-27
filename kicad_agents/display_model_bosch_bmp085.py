"""Draft display-only BMP085 geometry from Bosch datasheet pp. 20 and 22.

The 5 mm LCC8 body, 4.7 mm lid, centred 0.5 mm vent and pad layout use
the manufacturer's dimensions. Materials, cavity depth and dot size are
illustrative. This is a prototype, not fabrication geometry.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid BMP085 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    base = cq.Workplane('XY').box(5, 5, .7).edges('|Z').fillet(.15).translate((0, 0, .35))
    add('ceramic', base.val())
    lid = (cq.Workplane('XY').box(4.7, 4.7, .5).edges('|Z').fillet(.4)
           .translate((0, 0, .95)))
    bore = cq.Workplane('XY').circle(.25).extrude(.3).translate((0, 0, .9))
    add('coating', lid.cut(bore).val())
    add('pin_indicator', cq.Workplane('XY').circle(.248).extrude(.001).translate((0, 0, .9)).val())
    # Page 22: pin 1 is upper left with the logo to the left of the vent.
    add('pin_indicator', cq.Workplane('XY').circle(.10).extrude(.001).translate((-2, 2, 1.2)).val())
    for x in (-1.835, 1.835):
        for y in (-1.27, 0, 1.27):
            add('termination', cq.Workplane('XY').box(1.07, .6, .005).translate((x, y, -.0025)).val())
    add('termination', cq.Workplane('XY').box(.6, 1.07, .005).translate((0, -1.835, -.0025)).val())
    # Pad 8 reaches 1.95 mm inward from the upper edge and has an angled
    # inner end (page 20). The 60-degree end and small corner are illustrative.
    pad8 = (cq.Workplane('XY').polyline([(-.3, 2.37), (.3, 2.37),
                                       (.3, .42), (-.3, .7664)])
            .close().extrude(.005).translate((0, 0, -.005)))
    add('termination', pad8.val())
    return dict(groups), np.array([-2.5, -2.5, -.005]), np.array([2.5, 2.5, 1.201]), {'drawing_based': 1}
