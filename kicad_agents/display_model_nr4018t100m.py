"""Taiyo Yuden NR 4018, 2021 catalogue p. 52. Display at maximum height."""
PART = "electronic_inductor_4_mm_x_4_mm_10_micro_henry_taiyo_yuden_nr4018t100m"
PACKAGE = "nr4018"
BOUNDS = [4., 4., 1.8]
PAGE = 3
MATERIALS = {
    "ceramic": ("plastic", [.12, .12, .13], .48),
    "coating": ("plastic", [.050, .047, .049], .39),
    "termination": ("metal", [.64, .62, .60], .25),
}


def solids():
    import cadquery as cq
    # Rotate the catalogue view so the two electrodes are left and right.
    profile = [(-2, -1.39), (-1.75, -1.68), (-1.75, -1.89), (-1.64, -2),
               (1.64, -2), (1.75, -1.89), (1.75, -1.68), (2, -1.39),
               (2, 1.39), (1.75, 1.68), (1.75, 1.89), (1.64, 2),
               (-1.64, 2), (-1.75, 1.89), (-1.75, 1.68), (-2, 1.39)]
    for z in (.10, 1.37):
        yield "ceramic", (cq.Workplane("XY", origin=(0, 0, z)).polyline(profile).close()
                          .extrude(.43).edges().fillet(.034).val())
    yield "coating", (cq.Workplane("XY", origin=(0, 0, .53)).rect(3.86, 3.82)
                      .extrude(.84).edges("|Z").fillet(.72).val())
    for side in (-1, 1):
        yield "termination", (cq.Workplane("XY").box(1.10, 3.30, .10)
                              .edges("|Z").fillet(.11).translate((side * 1.25, 0, .05)).val())
