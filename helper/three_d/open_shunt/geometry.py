"""Drawing-based open-top two-contact jumper shunt display geometry.

Dimensions and pitch come from the local drawings. Internal spring geometry,
notch widths where undimensioned and surface appearance are illustrative.
No pins or PCB are included. This is not manufacturing CAD.
"""
from collections import defaultdict

import cadquery as cq
import numpy as np


def build(pitch):
    if pitch == 2.54:
        length, depth, height, notch_width, notch_drop = 5.0, 2.38, 6.0, 1.54, 2.35
    elif pitch == 2.0:
        length, depth, height, notch_width, notch_drop = 4.0, 2.0, 3.5, 1.0, 1.8
    else:
        raise ValueError('Only reviewed 2.00 and 2.54 mm pitches are supported')

    body = cq.Workplane('XY').box(length, depth, height, centered=(True, True, False))
    body = body.edges('|Z').chamfer(.06)
    # Open bottom cavity, with a thin top bridge around the open-top notch.
    cavity = (cq.Workplane('XY').box(length - .70, depth - .60, height - .30,
                                    centered=(True, True, False)).translate((0, 0, -.05)))
    body = body.cut(cavity)
    radius = notch_width / 2
    centre_z = height - notch_drop + radius
    notch = (cq.Workplane('XZ', origin=(0, depth / 2 + .05, 0))
             .moveTo(-radius, height + .05).lineTo(-radius, centre_z)
             .threePointArc((0, centre_z - radius), (radius, centre_z))
             .lineTo(radius, height + .05).close().extrude(depth + .1))
    body = body.cut(notch)

    # An illustrative conducting bridge with two internal contact springs;
    # the drawing allows either tin or gold plating for this series.
    bar = (cq.Workplane('XY').box(pitch + .32, .28, .22, centered=(True, True, False))
           .translate((0, 0, height - .66)))
    arms = [cq.Workplane('XY').box(.24, .45, height - .95, centered=(True, True, False))
            .translate((x, 0, .30)) for x in (-pitch / 2, pitch / 2)]
    contact = bar
    for arm in arms:
        contact = contact.union(arm)

    groups = defaultdict(lambda: dict(vertices=[], normals=[], triangles=[]))
    counts = {}
    for role, obj in [('coating', body), ('termination', contact)]:
        shape = obj.val()
        if not shape.isValid() or len(shape.Solids()) != 1:
            raise ValueError(f'Expected a valid single {role} solid')
        counts[role] = len(shape.Faces())
        for face in shape.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(j + offset for j in t) for t in triangles)
    points = np.concatenate([np.asarray(g['vertices']) for g in groups.values()])
    lower, upper = points.min(axis=0), points.max(axis=0)
    if not np.allclose(upper - lower, [length, depth, height], atol=.03, rtol=0):
        raise ValueError(f'Unexpected shunt envelope {(upper-lower).tolist()}')
    return dict(groups), lower, upper, counts
