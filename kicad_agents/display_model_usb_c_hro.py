"""Drawing-based, display-only HRO TYPE-C-31-M-12 comparison geometry.

Millimetres; mating opening faces negative Y. This is not manufacturer CAD or
a footprint. Shell openings, tongue depth, contacts and stake profiles are
illustrative where the drawing does not dimension their fine features.
"""
from collections import defaultdict

import cadquery as cq
import numpy as np


def _rounded_box(x, y, z, radius):
    return cq.Workplane('XY').box(x, y, z).edges('|Y').fillet(radius)


def build():
    # The published shell envelope is 8.94 x 7.35 x 2.56 mm. Four stakes
    # extend below the shell; their fine shapes are display approximations.
    outer = _rounded_box(8.94, 7.35, 2.56, 1.12).translate((0, 0, 1.28))
    cavity = _rounded_box(8.34, 6.30, 1.98, .88).translate((0, -.53, 1.28))
    shell = outer.cut(cavity)
    # The drawing shows paired top retention apertures and a central group of
    # three marks. Their exact profiles and depths are not dimensioned.
    for x in (-2.70, 2.70):
        shell = shell.cut(cq.Workplane('XY').box(1.12, .54, .60).translate((x, 1.86, 2.48)))
    for x in (-.34, 0, .34):
        shell = shell.cut(cq.Workplane('XY').box(.17, .55, .60).translate((x, .40, 2.48)))

    # A dark central tongue and two rows of eight individual contacts make the
    # mating face legible. Contact length and exact plastic shade are inferred.
    tongue = cq.Workplane('XY').box(6.69, 4.45, .68).translate((0, -1.10, 1.28))
    contacts = []
    for z in (.91, 1.65):
        for i in range(8):
            x = (i - 3.5) * .50
            contacts.append(cq.Workplane('XY').box(.20, 1.38, .045).translate((x, -2.59, z)))
    # Sixteen rear tails: the end view gives the symmetric centre spacings
    # 0.50, 1.50, 2.50, 3.50, 4.55, 5.05, 6.15 and 6.65 mm.
    # The recommended board layout merges some signals into twelve pads;
    # these separate tails depict the part, not its land pattern.
    tail_centres = [-3.325, -3.075, -2.525, -2.275, -1.75, -1.25, -.75, -.25,
                     .25, .75, 1.25, 1.75, 2.275, 2.525, 3.075, 3.325]
    for x in tail_centres:
        contacts.append(cq.Workplane('XY').box(.20, .64, .10).translate((x, 3.70, .05)))
    # Four mounting stakes. Taper the exposed ends and extend their roots
    # into the rounded shell, avoiding detached rectangular feet. The precise
    # stamped-metal profile is not dimensioned and remains illustrative.
    stakes = []
    for x in (-4.17, 4.17):
        for y in (-2.09, 2.09):
            tip = (cq.Workplane('XY').workplane(offset=-.70).center(x, y).rect(.44, .54)
                   .workplane(offset=.22).rect(.60, .80).loft(combine=True))
            root = cq.Workplane('XY').box(.60, .80, 1.03).translate((x, y, .035))
            stakes.append(tip.union(root))

    shapes = {'termination': [shell] + stakes, 'coating': [tongue], 'ceramic': contacts}
    groups = defaultdict(lambda: dict(vertices=[], normals=[], triangles=[]))
    counts = {}
    for role, workplanes in shapes.items():
        counts[role] = len(workplanes)
        for workplane in workplanes:
            shape = workplane.val()
            if not shape.isValid() or not shape.Solids():
                raise ValueError(f'Invalid procedural {role} solid')
            for face in shape.Faces():
                vertices, triangles = face.tessellate(.004, .08)
                group = groups[role]
                offset = len(group['vertices'])
                group['vertices'].extend(v.toTuple() for v in vertices)
                group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
                group['triangles'].extend(tuple(i + offset for i in triangle) for triangle in triangles)
    points = np.concatenate([np.asarray(g['vertices']) for g in groups.values()])
    lower, upper = points.min(axis=0), points.max(axis=0)
    if counts != {'termination': 5, 'coating': 1, 'ceramic': 32}:
        raise ValueError('Unexpected shell, stake or contact count')
    if not np.allclose(upper - lower, [8.94, 7.695, 3.26], atol=.03, rtol=0):
        raise ValueError(f'Unexpected procedural bounds {(upper-lower).tolist()}')
    return dict(groups), lower, upper, counts
