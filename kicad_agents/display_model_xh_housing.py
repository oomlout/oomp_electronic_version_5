"""Build a transient display mesh from an existing XH housing reference STEP."""
import cadquery as cq
import numpy as np


def build(path, expected_bounds):
    shape = cq.importers.importStep(str(path)).val()
    if not shape.isValid() or len(shape.Solids()) != 1:
        raise ValueError('Expected one valid housing solid')
    b = shape.BoundingBox()
    if not np.allclose([b.xlen, b.ylen, b.zlen], expected_bounds, atol=.02):
        raise ValueError('Housing STEP bounds differ from its drawing reference')
    group = dict(vertices=[], normals=[], triangles=[])
    for face in shape.Faces():
        vertices, triangles = face.tessellate(.003, .08)
        offset = len(group['vertices'])
        group['vertices'].extend(v.toTuple() for v in vertices)
        group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
        group['triangles'].extend(tuple(j + offset for j in t) for t in triangles)
    points = np.array(group['vertices'])
    if not len(points):
        raise ValueError('No housing faces found')
    return {'coating': group}, points.min(axis=0), points.max(axis=0), {'reference_housing': len(shape.Faces())}
