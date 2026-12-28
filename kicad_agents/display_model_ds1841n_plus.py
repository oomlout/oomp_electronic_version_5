"""DS1841N+ Pin one upper left."""
PART = "electronic_ic_interface_digital_potentiometer_tdfn_10_ep_maxim_integrated_ds1841n_plus"
PACKAGE = "ds1841n_plus"
BOUNDS = [3, 3, 0.8]
PAGE = 1
MARKING = dict(policy="verified_literal", text="1841", physical_aspect=True,
               maximum_width_mm=1.39,maximum_height_mm=.42,rotation_degrees=270,offset_x_mm=-.6)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, depth, height = BOUNDS
    body = box(0, 0, .02, size, depth, height-.02).edges("|Z").fillet(.036).edges(">Z").fillet(.025)
    lands = [(s*1.30, (i-2)*.5, .40,.24) for i in range(5) for s in (-1,1)]
    lands.append((0,0,1.58,2.35))
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
