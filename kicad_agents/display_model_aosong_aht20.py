"""Draft display-only AHT20 from Aosong July 2024 datasheet p. 1.

Nominal 3 x 3 x 1 mm overall, 2.8 mm lid, 1.1 x 0.4 mm vent and
six pads follow the drawing. Vent depth, material and substrate thickness are
illustrative. Not intended as a mechanical or footprint model.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np
    groups = defaultdict(lambda: {"vertices": [], "normals": [], "triangles": []})
    def add(role, solid):
        if not solid.isValid():
            raise ValueError("Invalid AHT20 display geometry")
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group["vertices"])
            group["vertices"].extend(v.toTuple() for v in vertices)
            group["normals"].extend(face.normalAt(v).toTuple() for v in vertices)
            group["triangles"].extend(tuple(offset+i for i in t) for t in triangles)
    add("ceramic", cq.Workplane("XY").box(3, 3, .10).translate((0, 0, .05)).val())
    lid = (cq.Workplane("XY").box(2.8, 2.8, .9)
           .edges("|Z").fillet(.10).edges(">Z").fillet(.08)
           .translate((0, 0, .55)))
    vent = cq.Workplane("XY").slot2D(1.1, .4).extrude(.12).translate((0, .8, .9))
    lid = lid.cut(vent)
    add("coating", lid.val())
    add("pin_indicator", cq.Workplane("XY").slot2D(1.09, .39).extrude(.005).translate((0, .8, .90)).val())
    for x in (-1.0, 1.0):
        for y in (-1.0, 0, 1.0):
            add("termination", cq.Workplane("XY").box(.55, .4, .005).translate((x, y, .0025)).val())
    return dict(groups), np.array([-1.5, -1.5, 0.]), np.array([1.5, 1.5, 1.]), {"drawing_based": 1}
