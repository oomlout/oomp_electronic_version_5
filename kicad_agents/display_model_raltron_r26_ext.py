"""R26 tuning fork with formed leads. Dimensions in millimetres."""
PART = "electronic_crystal_dt_26_surface_mount_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_raltron_r26_32_768_12_5_ext_smd_tr"
PACKAGE = "raltron_r26_ext"
BOUNDS = [9.10, 2.80, 1.90]
PAGE = 1
MATERIALS = {"coating": ("metal", [.63, .62, .57], .23),
             "ceramic": ("plastic", [.049, .043, .041], .36),
             "termination": ("metal", [.64, .62, .60], .25)}


def solids():
    import cadquery as cq

    can = cq.Workplane("YZ", origin=(-6.10, 0, .95)).circle(.95).extrude(6.1)
    yield "coating", can.edges("<X").fillet(.13).edges(">X").fillet(.055).val()
    yield "ceramic", cq.Workplane("YZ", origin=(0, 0, .95)).circle(.85).extrude(.05).val()
    for s in (-1, 1):
        # Spread and bend from the seal to the two parallel feet.
        y = s*1.27
        path = cq.Wire.makePolygon([cq.Vector(.05, s*.37, .95), cq.Vector(.82, s*.37, .95),
                                    cq.Vector(1.25, y, .13), cq.Vector(3., y, .13)])
        wire = cq.Workplane("YZ", origin=(.05, s*.37, .95)).circle(.13)
        yield "termination", wire.sweep(path, transition="right").val()
