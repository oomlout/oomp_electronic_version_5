"""Staging-only Bosch BMP384 display geometry from datasheet pp. 48-49.

This model follows the 2 x 2 x 0.95 mm package, 1 mm central port and ten
underside pads. The hollow pin-one ring follows the marking diagram; its
size, cavity depth and materials are illustrative. Not fabrication CAD.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid BMP384 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            for tri in triangles:
                a, b, c = (np.asarray(vertices[i].toTuple()) for i in tri)
                if np.linalg.norm(np.cross(b - a, c - a)) > 1e-12:
                    group['triangles'].append(tuple(offset + i for i in tri))

    add('ceramic', cq.Workplane('XY').box(2, 2, .13).translate((0, 0, .065)).val())
    cap = (cq.Workplane('XY').box(1.8, 1.8, .82)
           .edges('|Z').fillet(.24).edges('>Z').fillet(.22)
           .translate((0, 0, .54)))
    cap = cap.cut(cq.Workplane('XY').circle(.5).extrude(.31).translate((0, 0, .65)))
    add('coating', cap.val())
    add('pin_indicator', cq.Workplane('XY').circle(.498).extrude(.001).translate((0, 0, .651)).val())
    # Hollow ring in upper-right corner in the top marking diagram.
    ring = cq.Workplane('XY').circle(.08).circle(.05).extrude(.001).translate((.58, .58, .95))
    add('pin_indicator', ring.val())
    for x in (-.765, .765):
        for y in (-.5, 0, .5):
            add('termination', cq.Workplane('XY').box(.27, .285, .005).translate((x, y, -.0025)).val())
    for y in (-.765, .765):
        for x in (-.25, .25):
            add('termination', cq.Workplane('XY').box(.285, .27, .005).translate((x, y, -.0025)).val())
    return dict(groups), np.array([-1., -1., -.005]), np.array([1., 1., .951]), {'procedural': 1}
