"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_battery_holder_aaa_through_hole_2_cell_series_memory_protection_devices_bh2aaapc"
PACKAGE = "mpd_bh2aaapc"
BOUNDS = [51.6, 25.2, 24.64]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    z = 11.94
    tray = box(0, 0, z, 51.6, 25.2, 12.7).edges("|Z").fillet(1.25)
    for side in (-1, 1):
        tray = tray.cut(box(0, side*6.1, z+1.65, 48.6, 11, 12).edges("|Z").fillet(.63))
        tray = tray.cut(disc(.2, side*8.765, z-.1, 1.18, 2))
        tray = tray.cut(disc(.2, side*8.765, z+.635, 2.54, 1.1))
        for x in (-13, 13):
            tray = tray.cut(box(x, side*12, z+8, 12, 4, 6).edges("|Y").fillet(1.4))
        yield "termination", box(24.1, side*6.35, 0, .64, .81, z+6.4).val()
        for hand in (-1, 1):
            y = 6.35*side
            x = 14*hand
            ring = disc(x,y,z+1.65,2,.17).cut(disc(x,y,z+1.6,1.75,.3))
            yield "coating", ring.val()
            yield "coating", box(x,y,z+1.65,2.66,.4,.17).val()
            if hand != side:
                yield "coating", box(x,y,z+1.65,.4,2.66,.17).val()
            stud = cq.Workplane("YZ", origin=(hand*23.4,y,z+7)).circle(2.5).extrude(1.18*hand)
            yield "termination", stud.edges().fillet(.18).val()
        # Tilted half turns avoid expensive spline projections during tessellation.
        import math
        tilt = math.degrees(math.asin(.5 / 3.46))
        half = cq.Workplane("XZ").moveTo(3.46, 0).circle(.29).revolve(180, (0, 0), (0, 1))
        turn = half.val().rotate((0,0,0), (0,1,0), tilt)
        for arc in range(6):
            piece = turn.rotate((0,0,0), (0,0,1), 180*(arc%2)).translate((0,0,arc+.5))
            yield "termination", piece.rotate((0,0,0),(0,1,0),-90*side).translate((23.56*side, side*6.35,z+7))
    yield "termination", box(-24.21,0,z+6,.34,15,2).val()
    yield "coating", tray.val()
