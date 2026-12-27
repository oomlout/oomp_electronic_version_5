"""Unregistered, display-only 4UCON 20329 micro-USB-B receptacle prototype.

Manufacturer drawing 20329 sheet 1 establishes the 7.5 x 5.4 mm shell,
8.02 mm reference overall width, 2.70 mm reference height, and five contacts
on 0.65 mm centers. The mouth, tongue, tabs, seams and contact shapes below
are simplified interpretations of that drawing; they are not fabrication
geometry. No marking is asserted: an exact-product photo remains necessary.
"""
from collections import defaultdict


def build():
    import cadquery as cq
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + i for i in triangle) for triangle in triangles)

    # The XZ extrusion points towards negative Y. Open the front of the shell,
    # leaving a small rear wall; the corner cuts suggest the drawn USB mouth.
    outer = [(-3.75, .65), (-3.75, 2.50), (-3.55, 2.70),
             (3.55, 2.70), (3.75, 2.50), (3.75, .65),
             (3.30, .20), (-3.30, .20)]
    inner = [(-3.36, .76), (-3.36, 2.30), (-3.18, 2.50),
             (3.18, 2.50), (3.36, 2.30), (3.36, .76),
             (3.02, .41), (-3.02, .41)]
    shell = cq.Workplane('XZ').polyline(outer).close().extrude(5.4).translate((0, 2.7, 0))
    cavity = cq.Workplane('XZ').polyline(inner).close().extrude(5.25).translate((0, 2.55, 0))
    add('coating', shell.cut(cavity).val())
    # Side retention wings extend to the dimensioned reference width of 8.02.
    for x in (-3.88, 3.88):
        foot = cq.Workplane('XY').box(.26, 1.15, .20).translate((x, -.95, .10))
        add('coating', foot.val())
    # LCP insulator and five contact strips. Their fine contours and finishes
    # are not dimensioned in the drawing and remain explicitly illustrative.
    # Sheet 1's front and section views put the insulator tongue near the
    # upper part of the mouth, with contacts facing down into the opening.
    tongue = cq.Workplane('XY').box(3.5, 3.9, .38).translate((0, .15, 1.85))
    rear = cq.Workplane('XY').box(6.2, .35, 1.8).translate((0, 2.35, 1.35))
    add('ceramic', tongue.union(rear).val())
    for x in (-1.3, -.65, 0., .65, 1.3):
        strip = cq.Workplane('XY').box(.25, 3.5, .035).translate((x, -.02, 1.6425))
        pad = cq.Workplane('XY').box(.25, .8, .12).translate((x, 2.30, .06))
        add('termination', strip.val())
        add('termination', pad.val())

    return dict(groups), np.array([-4.01, -2.7, 0.]), np.array([4.01, 2.7, 2.7]), {'procedural': 1}
