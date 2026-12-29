"""Display-only AYZ0202AGRL approximation from C&K AYZ drawing p. 2.

The 7.2 x 3.5 mm body, 1.5 mm body height, 1 mm actuator projection,
six terminals and two locating pegs follow the drawing. Lead bends, cover
seams, slider position and finishes are illustrative, not fabrication CAD.
"""
from collections import defaultdict


PART = "electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl"
PACKAGE = "ayz0202agrl"
PAGE = 2
BOUNDS = [7.2, 6., 3.]
MATERIALS = {
    "coating": ("metal", [.55, .57, .59], .28),
    "ceramic": ("plastic", [.032, .032, .032], .35),
    "termination": ("metal", [.70, .71, .72], .28),
    "slider": ("plastic", [.80, .79, .75], .35),
    "pin_indicator": ("plastic", [.80, .79, .75], .35),
}


def build():
    """Retain the original standalone switch preview interface."""
    import numpy as np

    groups = defaultdict(lambda: {'vertices': [], 'normals': [], 'triangles': []})

    def add(role, solid):
        for face in solid.Faces():
            vertices, triangles = face.tessellate(.01, .08)
            group = groups[role]
            offset = len(group['vertices'])
            group['vertices'].extend(v.toTuple() for v in vertices)
            group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
            group['triangles'].extend(tuple(offset + i for i in t) for t in triangles)

    for role, solid in solids():
        add("ceramic" if role == "slider" else role, solid)
    return dict(groups), np.array([-3.6, -3., -.5]), np.array([3.6, 3., 2.5]), {'procedural': 1}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Mounting plane at zero. Slider in position 1 adjacent to terminals 4–6.
    body = box(0, 0, .30, 7.0, 3.5, 1.05).edges("|Z").fillet(.11)
    opening = box(0, -1.12, 1.28, 3.55, 1.35, .45)
    yield "ceramic", body.cut(opening).val()
    cover = box(0, 0, 1.35, 7.2, 3.5, .15)
    for side in (-1, 1):
        for edge in (-1, 1):
            cover = cover.cut(box(side*3.43, edge*1.48, 1.30, .56, .65, .3))
        cover = cover.union(box(side*3.535, 0, .44, .13, 2.29, .94))
        detent = box(side*.64, .16, 1.43, .45, .43, .08).edges("|Z").fillet(.12)
        cover = cover.cut(detent)
    yield "coating", cover.cut(opening).val()
    yield "pin_indicator", box(-.9, -1.10, 1.35, 1.5, 1.2, 1.15).edges("|Z").fillet(.05).val()
    yield "slider", box(0, -1.1, 1.28, 3.55, 1.2, .07).val()
    for x in (-2.5, 0., 2.5):
        for sign in (-1, 1):
            path = [(1.65, .30), (1.87, .30), (2.25, 0), (3., 0),
                    (3., .2), (2.32, .2), (1.94, .50), (1.65, .50)]
            leg = cq.Workplane("YZ", origin=(x-.25, 0, 0))
            yield "termination", leg.polyline([(sign*y, z) for y, z in path]).close().extrude(.5).val()
    for x in (-1.5, 1.5):
        peg = cq.Workplane("XY", origin=(x, 0, -.5)).circle(.4).extrude(.8)
        yield "ceramic", peg.edges("<Z").chamfer(.2).val()
