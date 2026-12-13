"""Drawing-based display geometry for four vertical IDC box headers."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Dimensions:
    columns: int
    pitch: float
    length: float
    depth: float
    height: float
    lead: float
    standoff: float
    contact: float
    key_width: float
    key_height: float
    cavity_length: float
    cavity_depth: float


DIMENSIONS = {
    'C5665': Dimensions(5, 2.54, 20.30, 9.00, 8.80, 3.50, .20, .64, 4.50, 6.30, 18.00, 6.57),
    'C3406': Dimensions(8, 2.54, 27.92, 9.00, 8.80, 3.50, .20, .64, 4.50, 6.30, 25.62, 6.57),
    'C3405': Dimensions(10, 2.54, 33.02, 8.90, 8.80, 3.25, .20, .64, 4.50, 7.10, 30.72, 6.50),
    'C5661': Dimensions(5, 2.00, 17.30, 5.50, 5.70, 2.80, 0, .50, 4.00, 4.00, 16.20, 4.40),
}


def build(reference):
    import cadquery as cq
    import numpy as np

    dim = DIMENSIONS[reference]
    bottom_of_opening = dim.height - dim.key_height
    rim_bevel = .20
    shroud = cq.Workplane('XY').box(dim.length, dim.depth, dim.height, centered=(True, True, False))
    cavity = cq.Workplane('XY').box(dim.cavity_length, dim.cavity_depth, dim.key_height,
                                    centered=(True, True, False)).translate((0, 0, bottom_of_opening))
    bevel = (cq.Workplane('XY', origin=(0, 0, dim.height - rim_bevel))
             .rect(dim.cavity_length, dim.cavity_depth).workplane(offset=rim_bevel + .02)
             .rect(dim.cavity_length + 2 * rim_bevel, dim.cavity_depth + 2 * rim_bevel).loft())
    opening = (cq.Workplane('XY').box(dim.key_width, dim.depth / 2, dim.key_height + .1,
                                      centered=(True, True, False))
               .translate((0, -dim.depth / 2, bottom_of_opening)))
    shroud = shroud.cut(cavity).cut(bevel).cut(opening)

    first = -(dim.columns - 1) * dim.pitch / 2
    triangle_top = dim.height - .62
    triangle = (cq.Workplane('XZ', origin=(0, -dim.depth / 2 + .13, 0))
                .polyline([(first - .44, triangle_top), (first + .44, triangle_top),
                           (first, triangle_top - .73)]).close().extrude(.16))
    shroud = shroud.cut(triangle)
    if dim.standoff:
        for x in (first, -first):
            for y in (-dim.depth / 2 + .48, dim.depth / 2 - .48):
                foot = cq.Workplane('XY').box(.75, .50, dim.standoff + .01,
                                              centered=(True, True, False))
                shroud = shroud.union(foot.translate((x, y, -dim.standoff)))

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        if not solid.isValid():
            raise ValueError(f'Invalid IDC display geometry for {reference}')
        group = groups[role]
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.015, .09)
            offset = len(group['vertices'])
            group['vertices'].extend(vertex.toTuple() for vertex in vertices)
            group['normals'].extend(face.normalAt(vertex).toTuple() for vertex in vertices)
            group['triangles'].extend(tuple(offset + index for index in triangle) for triangle in triangles)

    add('coating', shroud.val())
    contact_height = dim.height - .32 + dim.lead
    pin = (cq.Workplane('XY').box(dim.contact, dim.contact, contact_height, centered=(True, True, False))
           .edges('#Z').chamfer(.09).val())
    for index in range(dim.columns):
        for y in (-dim.pitch / 2, dim.pitch / 2):
            add('termination', pin.translate((first + index * dim.pitch, y, -dim.lead)))

    vertices = np.concatenate([group['vertices'] for group in groups.values()])
    return groups, vertices.min(axis=0), vertices.max(axis=0), {}
