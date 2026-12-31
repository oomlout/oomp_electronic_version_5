"""SI4721-B20-GMR display model. Silicon Laboratories Si4720/21-B20 Rev. 1.0, PDF pp. 5, 24–25 supply and controls, p. 41 pinout, p. 42 order, p. 43 marking, pp. 44–46 package and PCB land pattern. Skyworks SI4721-B20-GMR reel of 2500, discontinued."""
PART = "electronic_ic_rf_fm_transceiver_qfn_20_ep_skyworks_si4721_b20_gmr"
PACKAGE = "skyworks_si4721"
BOUNDS = [3.0, 3.0, 0.55]
PAGE = 43
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MARKING = dict(policy="verified_literal", text='2120', rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=1.93, maximum_height_mm=0.59,
               offset_x_mm=0.82, offset_y_mm=-0.15)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    body = box(0, 0, .02, 3., 3., .53, .035)
    yield "coating", body.cut(disc(-1.0, 1.0, .541, .25, .04))
    yield "pin_indicator", disc(-1.0, 1.0, .540, .25, .003)
    outline = [(-.85, -.85), (.85, -.85), (.85, .85), (-.63, .85), (-.85, .63)]
    yield "termination", (cq.Workplane("XY").polyline(outline).close()
                          .extrude(.08).edges("|Z").fillet(.036).val())
    for side in (-1, 1):
        for n in (-1, 1):
            yield "termination", box(side*1.265, n*1.265, 0, .32, .32, .08, .015)
        for i in (-.75, -.25, .25, .75):
            yield "termination", box(i, side*1.30, 0, .25, .40, .10, .018)
            yield "termination", box(side*1.30, i, 0, .40, .25, .10, .018)
