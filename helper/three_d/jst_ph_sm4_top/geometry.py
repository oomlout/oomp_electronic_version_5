"""Display geometry for JST PH SM4 top-entry headers.

Nominal overall width follows the JST family drawing, the 5 mm housing depth,
6.6 mm height and 2 mm contact pitch. The moulded pin-one indicator follows the
drawing and KiCad footprint. Recesses, wall thickness, terminal bends and
reinforcement geometry are illustrative. This is a display model.
"""
from collections import defaultdict


def build(positions):
    import cadquery as cq
    import numpy as np

    if positions not in range(2, 17):
        raise ValueError('JST PH SM4 top-entry supports 2 to 16 positions')
    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .1)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + index for index in triangle) for triangle in triangles)

    width = 2 * (positions - 2) + 7.95
    contact_span = 2 * (positions - 1)
    housing = cq.Workplane('XY').box(width, 5.0, 6.6, centered=(True, True, False))
    cavity = cq.Workplane('XY').box(contact_span + 1.3, 3.0, 5.0, centered=(True, True, False)).translate((0, 0, 2.0))
    housing = housing.cut(cavity)
    # A central latch opening interrupts the top of the rear wall.
    notch = cq.Workplane('XY').box(contact_span + .5, .9, 2.0, centered=(True, True, False)).translate((0, 2.3, 4.8))
    housing = housing.cut(notch)
    # JST locates circuit one on the solder-foot side of the top rim.
    pin_one = cq.Workplane('XY').box(.65, .55, .4, centered=(True, True, False))
    housing = housing.cut(pin_one.translate((-contact_span / 2, -2.15, 6.35)))
    for side in (-1, 1):
        slot = cq.Workplane('XY').box(.85, .7, 3.0, centered=(True, True, False)).translate((side * (width / 2 - .85), -2.25, 1.4))
        housing = housing.cut(slot)
        recess = cq.Workplane('XY').box(1.15, 1.9, .35, centered=(True, True, False)).translate((side * (width / 2 - .575), 0, 0))
        housing = housing.cut(recess)
    add('coating', housing.val())

    # Each post rises into the cavity and bends toward the external solder pad.
    for index in range(positions):
        x = 2.0 * index - contact_span / 2.0
        post = cq.Workplane('XY').box(.45, .45, 5.6, centered=(True, True, False)).translate((x, .75, .5))
        foot = cq.Workplane('XY').box(.65, 2.4, .18, centered=(True, True, False)).translate((x, -3.3, 0))
        add('termination', post.val())
        add('termination', foot.val())
    # Side reinforcement anchors use the centres shown in the KiCad footprint.
    for side in (-1, 1):
        anchor = cq.Workplane('XY').box(1.15, 1.9, .35, centered=(True, True, False)).translate((side * (width / 2 - .575), 0, 0))
        add('termination', anchor.val())

    vertices = np.asarray([vertex for group in groups.values() for vertex in group['vertices']])
    return dict(groups), vertices.min(axis=0), vertices.max(axis=0), {'procedural': 1}
