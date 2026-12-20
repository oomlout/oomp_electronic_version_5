"""Preliminary drawing-based, display-only JST XHP-1 housing geometry.

The external single-circuit latch is reconstructed from the silhouette on
page 4 of the JST XH drawing. Undimensioned profiles and cavities are
illustrative; this draft is not manufacturer CAD or manufacturing geometry.
"""
import cadquery as cq
import numpy as np


def build():
    # Construct upright in drawing coordinates: the 7.5 mm direction is the
    # mating axis. Reserve the 4.8 x 5.7 mm envelope for the top flange and the
    # side latch rather than growing an already full-size rectangular body.
    body = cq.Workplane('XY').box(4.30, 5.00, 6.85, centered=(True, True, False))
    flange = (cq.Workplane('XY').box(4.80, 5.70, .70, centered=(True, True, False))
              .translate((0, 0, 6.80)))
    # The drawing also calls out a 0.25 mm projection at the mating end.
    end_lip = (cq.Workplane('XY').box(4.30, 5.00, .25, centered=(True, True, False))
               .translate((0, 0, -.25)))
    housing = body.union(flange).union(end_lip)

    # Distinctive central spring tongue on the side, based on the outlined
    # front elevation. Detailed widths, thickness and deflection are inferred.
    outline = [(-.38, 6.82), (-.46, 4.02), (-1.00, 3.53), (-.50, 1.62),
               (.50, 1.62), (1.00, 3.53), (.46, 4.02), (.38, 6.82)]
    tongue = (cq.Workplane('XZ', origin=(0, -2.47, 0)).polyline(outline)
              .close().extrude(.38))
    housing = housing.union(tongue)

    # The one electrical cavity and adjacent retention recess are visible at
    # the end view. Their internal profiles and depths are not dimensioned.
    cavity = cq.Workplane('XY').box(1.24, 1.24, 7.85, centered=(True, True, False)).translate((0, -.55, -.30))
    recess = cq.Workplane('XY').box(1.25, .62, 1.30, centered=(True, True, False)).translate((0, 1.05, -.30))
    housing = housing.cut(cavity).cut(recess)
    shape = housing.val().rotate((0, 0, 0), (1, 0, 0), -90).translate((0, 0, 2.85))
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise ValueError('Expected one valid XHP-1 housing solid')
    group = dict(vertices=[], normals=[], triangles=[])
    for face in shape.Faces():
        vertices, triangles = face.tessellate(.003, .08)
        offset = len(group['vertices'])
        group['vertices'].extend(v.toTuple() for v in vertices)
        group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
        group['triangles'].extend(tuple(j + offset for j in t) for t in triangles)
    points = np.asarray(group['vertices'])
    lower, upper = points.min(axis=0), points.max(axis=0)
    if not np.allclose(upper - lower, [4.8, 7.75, 5.7], atol=.03, rtol=0):
        raise ValueError(f'Unexpected XHP-1 envelope {(upper - lower).tolist()}')
    return {'coating': group}, lower, upper, {'reference_housing': len(shape.Faces())}
