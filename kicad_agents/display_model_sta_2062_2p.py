"""STA 2062-2P in wire-entry view. Simplified spring mechanism for display."""
PART = "electronic_connector_poke_home_4_mm_pitch_surface_mount_2_pin_right_angle_sta_2062_2p"
PACKAGE = "sta_2062_2p"
BOUNDS = [13.10, 7.90, 4.50]
PAGE = 2
STUDIO_TURN = True  # Entry at negative X.
MATERIALS = {
    "housing": ("plastic", [.77, .61, .44], .41),
    "release": ("plastic", [.82, .66, .48], .45),
    "termination": ("metal", [.74, .68, .55], .28),
    "spring": ("metal", [.33, .29, .21], .37),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    profile = [(-6.55, .15), (-6.55, 1.0), (-5.05, 3.81), (-4.7, 4.0),
               (-.12, 4.0), (.33, 4.5), (4.38, 4.5), (5.7, 3.82),
               (6.15, 3.1), (6.15, .15)]
    body = cq.Workplane("XZ").polyline(profile).close().extrude(3.95, both=True)
    body = body.edges("|Y").fillet(.13)
    for y in (-2, 2):
        mouth = cq.Workplane("YZ", origin=(-6.7, y, 2.2)).circle(1.11).extrude(8.85)
        body = body.cut(mouth).cut(box(3.03, y, 4.18, 5.60, 3.13, 2.34))
        body = body.cut(box(-5.92, y, 2.2, 2.12, 3.2, .45))
        tab = box(2.97, y, 3.73, 5.02, 2.51, 1.46).edges("|Y and >Z").fillet(.58)
        tab = tab.cut(cq.Workplane("XY", origin=(1.58, y, 4.12)).circle(.67).extrude(.6))
        yield "release", tab.edges("|Z").fillet(.07).val()
        yield "termination", box(-4.43, y, .09, 4.24, 1.20, .18).edges("|Z").fillet(.075).val()
        yield "termination", box(5.63, y, .09, 1.84, 1.20, .18).edges("|Z").fillet(.05).val()
        yield "spring", box(-1.7, y, 1.37, 6.1, 1.32, .21).val()
        yield "spring", box(-2.82, y, 2.75, 2.42, 1.18, .17).rotate(
            (-2.82, y, 2.75), (-2.82, y+1, 2.75), 27).val()
    yield "housing", body.val()
