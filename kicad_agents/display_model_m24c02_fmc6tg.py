"""ST Fig. 19 UFDFPN8. Top view with CS or E0 lower left."""
PART = "electronic_ic_memory_serial_eeprom_2_kilobit_ufdfpn_8_stmicroelectronics_m24c02_fmc6tg"
PACKAGE = "ufdfpn_8"
BOUNDS = [2, 3, .55]
PAGE = 36
MARKING = dict(policy="verified_literal", text="4AFT", physical_aspect=True,
               rotation_degrees=90, maximum_width_mm=1.46, maximum_height_mm=.39,
               offset_x_mm=-.34, offset_y_mm=.30)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.45, .43, .39], .47),
}


def solids():
    import cadquery as cq

    z = .02
    body = (cq.Workplane("XY", origin=(0, 0, z))
            .box(2, 3, .55-z, centered=(True, True, False))
            .edges("|Z").fillet(.03).edges(">Z").fillet(.02))
    for x in (-.75, -.25, .25, .75):
        for y in (-1.25, 1.25):
            land = cq.Workplane("XY", origin=(x, y, 0)).box(
                .25, .4, z, centered=(True, True, False))
            yield "termination", land.edges("|Z").fillet(.086).val()
    pad = cq.Workplane("XY").rect(1.4, 1.2)
    yield "termination", pad.extrude(z).val()
    dot = cq.Workplane("XY", origin=(-.69, -1.12, .54)).circle(.098).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
