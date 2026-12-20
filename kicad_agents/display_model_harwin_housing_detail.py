"""Drawing-based side-detail draft for Harwin M20-106XX00 housings.

Augments an existing OOMP reference STEP transiently. Retention-window and
pin-one mark proportions are inferred from the manufacturer drawing, whose
fine feature sizes are not dimensioned. This is display-only geometry.
"""
import cadquery as cq
import numpy as np


def build(path, expected_bounds, positions):
    shape = cq.importers.importStep(str(path)).val()
    if not shape.isValid() or len(shape.Solids()) != 1 or not 1 <= positions <= 12:
        raise ValueError('Expected one valid Harwin housing and 1–12 positions')
    b = shape.BoundingBox()
    if not np.allclose([b.xlen, b.ylen, b.zlen], expected_bounds, atol=.02, rtol=0):
        raise ValueError('Reference housing bounds differ')
    if not np.isclose(b.xlen, 2.54 * positions + .20, atol=.02, rtol=0):
        raise ValueError('Position count and body width differ')

    cutters = []
    for i in range(positions):
        x = 2.54 * (i - (positions - 1) / 2)
        # The drawing shows one broad recess and a narrow retention feature
        # for every circuit, across the middle of the 14 mm housing length.
        outer = (cq.Workplane('XY').box(1.90, 5.10, .40, centered=(True, True, False))
                 .translate((x, b.ymin + 6.55, b.zmax - .35)))
        inner = (cq.Workplane('XY', origin=(x, b.ymin + 6.85, b.zmax - 1.05))
                 .slot2D(3.00, .68, angle=90).extrude(1.10))
        cutters.extend((outer.val(), inner.val()))
    # Pin-one triangle shown at the first circuit; a shallow engraving avoids
    # inventing a paint colour. Its exact size and depth are not dimensioned.
    x1 = -2.54 * (positions - 1) / 2
    arrow = (cq.Workplane('XY', origin=(0, 0, b.zmax - .12))
             .polyline([(x1 - .45, b.ymin + 3.8), (x1 + .45, b.ymin + 3.8),
                        (x1, b.ymin + 2.9)]).close().extrude(.18))
    cutters.append(arrow.val())
    shape = shape.cut(*cutters)
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise ValueError('Detailed housing must remain a single valid solid')
    group = dict(vertices=[], normals=[], triangles=[])
    for face in shape.Faces():
        vertices, triangles = face.tessellate(.003, .08)
        offset = len(group['vertices'])
        group['vertices'].extend(v.toTuple() for v in vertices)
        group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
        group['triangles'].extend(tuple(j + offset for j in t) for t in triangles)
    points = np.asarray(group['vertices'])
    lower, upper = points.min(axis=0), points.max(axis=0)
    if not np.allclose(upper - lower, expected_bounds, atol=.03, rtol=0):
        raise ValueError('Detail changed the housing envelope')
    return {'coating': group}, lower, upper, {'reference_housing': len(shape.Faces())}
