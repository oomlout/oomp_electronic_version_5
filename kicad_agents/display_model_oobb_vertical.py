"""Transient display mesh from a vertical OOBB header's existing STEP solids.

The source strip runs along Z and contacts along Y. Preserve that orientation
so the catalogue render represents the intended upright arrangement. No mesh
or CAD export is written.
"""
from collections import defaultdict

import cadquery as cq
import numpy as np


def build(path, positions, retained):
    shape = cq.importers.importStep(str(path)).val()
    if not shape.isValid():
        raise ValueError('Invalid source vertical header STEP')
    solids = shape.Solids()
    if len(solids) != len(retained) + 1:
        raise ValueError('Body/contact solid count differs from source map')
    groups = defaultdict(lambda: dict(vertices=[], normals=[], triangles=[]))
    counts = defaultdict(int)
    contact_centres = []
    bodies = []
    for solid in solids:
        box = solid.BoundingBox()
        if abs(box.ylen - 15.0) < .01 and abs(box.zlen - .64) < .02 and abs(box.xlen - .64) < .02:
            role = 'termination'
            contact_centres.append((box.zmin + box.zmax) / 2)
        elif abs(box.ylen - 2.5) < .02 and abs(box.xlen - 2.5) < .02:
            role = 'coating'
            bodies.append(solid)
        else:
            raise ValueError('Unexpected vertical-header solid bounds')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(index + offset for index in triangle) for triangle in triangles)
            counts[role] += 1
    if set(groups) != {'coating', 'termination'} or len(bodies) != 1:
        raise ValueError('Exactly one body and its contacts are required')
    body = bodies[0].BoundingBox()
    expected = [body.zmin + 1.27 + 2.54 * (n - 1) for n in retained]
    if len(contact_centres) != len(expected) or not np.allclose(sorted(contact_centres), expected, atol=.02):
        raise ValueError('Vertical contact positions differ from source map')
    points = np.array([p for group in groups.values() for p in group['vertices']])
    lower, upper = points.min(axis=0), points.max(axis=0)
    if not np.allclose(upper - lower, [2.5, 15, 2.54 * positions], atol=.02):
        raise ValueError('Unexpected vertical display bounds')
    return dict(groups), lower, upper, dict(counts)
