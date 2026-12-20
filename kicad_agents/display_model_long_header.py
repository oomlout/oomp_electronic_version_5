"""Display mesh from existing, uncoloured equal-pin header STEP solids.

The existing source model is only read. Face meshes are transient and no CAD
or mesh export is written. The generic reference finish is illustrative.
"""
from collections import defaultdict

import cadquery as cq
import numpy as np


def build(path, positions, retained):
    shape = cq.importers.importStep(str(path)).val()
    if not shape.isValid():
        raise ValueError('Invalid source header STEP')
    solids = shape.Solids()
    if len(solids) != len(retained) + 1:
        raise ValueError('Body/contact solid count differs from source map')
    groups = defaultdict(lambda: dict(vertices=[], normals=[], triangles=[]))
    counts = defaultdict(int)
    contact_centres = []
    for solid in solids:
        box = solid.BoundingBox()
        if abs(box.ylen - 15.0) < .01 and abs(box.xlen - .64) < .02:
            role = 'termination'
            contact_centres.append((box.xmin + box.xmax) / 2)
        elif abs(box.ylen - 2.5) < .02 and abs(box.zlen - 2.5) < .02:
            role = 'coating'
        else:
            raise ValueError('Unexpected solid bounds: cannot identify material')
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.003, .08)
            group = groups[role]
            offset = len(group['vertices'])
            # Rotate about X so the original equal-length Y pins stand upright.
            def rotate(v):
                x, y, z = v.toTuple()
                return (x, -z, y)
            group['vertices'].extend(rotate(v) for v in vertices)
            group['normals'].extend(rotate(face.normalAt(v)) for v in vertices)
            group['triangles'].extend(tuple(j + offset for j in t) for t in triangles)
            counts[role] += 1
    if set(groups) != {'coating', 'termination'}:
        raise ValueError('Both housing and contacts are required')
    centres = sorted(contact_centres)
    # Verify pitch and the exact populated positions, using the body bounds.
    body = next(s for s in solids if abs(s.BoundingBox().ylen - 2.5) < .02)
    b = body.BoundingBox()
    expected = [b.xmin + 1.27 + 2.54 * (n - 1) for n in retained]
    if len(centres) != len(expected) or not np.allclose(centres, expected, atol=.02):
        raise ValueError('Contact positions differ from the source map')
    all_vertices = np.array([p for g in groups.values() for p in g['vertices']])
    lower, upper = all_vertices.min(axis=0), all_vertices.max(axis=0)
    if not np.allclose(upper - lower, [2.54 * positions, 2.5, 15], atol=.02):
        raise ValueError('Unexpected display bounds')
    return dict(groups), lower, upper, dict(counts)
