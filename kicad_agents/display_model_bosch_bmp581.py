"""Staging-only display geometry from Bosch BMP581 datasheet pp. 68-70.

The board is 2 mm square; the lid, two 0.03 mm ports and ten pads follow the
manufacturer drawing. Cap height, cavity depth, materials and dot location
are illustrative. This is not fabrication geometry.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError('Invalid BMP581 geometry')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            # OCC can emit zero-area triangles at a tiny port's seam.  Such
            # faces create non-finite ray-tracing samples; exclude them.
            for tri in triangles:
                a, b, c = (np.asarray(vertices[i].toTuple()) for i in tri)
                if np.linalg.norm(np.cross(b - a, c - a)) > 1e-12:
                    group['triangles'].append(tuple(offset + i for i in tri))

    add('ceramic', cq.Workplane('XY').box(2, 2, .13).translate((0, 0, .065)).val())
    cap = (cq.Workplane('XY').box(1.85, 1.85, .62)
           .edges('|Z').fillet(.11).edges('>Z').fillet(.12)
           .translate((0, 0, .44)))
    for x, y in ((.335, .335), (.455, .455)):
        cap = cap.cut(cq.Workplane('XY').circle(.015).extrude(.21).translate((x, y, .55)))
        floor = cq.Workplane('XY').circle(.014).extrude(.001).translate((x, y, .551))
        add('pin_indicator', floor.val())
    add('coating', cap.val())
    # Approximate 0.2 mm pin-one dot, above-left of the readable marking.
    dot = cq.Workplane('XY').circle(.1).extrude(.001).translate((-.31, .44, .75))
    add('pin_indicator', dot.val())
    for x in (-.5, 0, .5):
        for y in (-.7625, .7625):
            add('termination', cq.Workplane('XY').box(.25, .275, .005).translate((x, y, -.0025)).val())
    for x in (-.7625, .7625):
        for y in (-.25, .25):
            add('termination', cq.Workplane('XY').box(.275, .25, .005).translate((x, y, -.0025)).val())
    return dict(groups), np.array([-1., -1., -.005]), np.array([1., 1., .751]), {'procedural': 1}
