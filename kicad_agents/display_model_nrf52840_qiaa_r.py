"""NRF52840-QIAA-R Pin one upper left."""
PART = "electronic_ic_microcontroller_arm_cortex_m4f_aqfn_73_ep_nordic_semiconductor_nrf52840_qiaa_r"
PACKAGE = "nrf52840_qiaa_r"
BOUNDS = [7, 7, 0.85]
PAGE = 974
MARKING = dict(policy="verified_literal", text="N52840\nQIAA", physical_aspect=True,
               maximum_width_mm=3.9,maximum_height_mm=1.65)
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
    lands = [(0,0,4.85,4.85)]
    for x, y in [
        (-1.25, 3.25),
        (-0.75, 3.25),
        (-0.25, 3.25),
        (0.25, 3.25),
        (0.75, 3.25),
        (1.25, 3.25),
        (1.75, 3.25),
        (2.25, 3.25),
        (2.75, 3.25),
        (3.25, -2.25),
        (-2.75, -2.5),
        (-2, -2.75),
        (-1, -2.75),
        (-0.5, -2.75),
        (0, -2.75),
        (0.5, -2.75),
        (1, -2.75),
        (1.5, -2.75),
        (2, -2.75),
        (3.25, -2.75),
        (-2.75, -3.25),
        (-2.25, -3.25),
        (-1.75, -3.25),
        (-1.25, -3.25),
        (-0.75, -3.25),
        (-0.25, -3.25),
        (0.25, -3.25),
        (0.75, -3.25),
        (1.25, -3.25),
        (1.75, -3.25),
        (2.25, -3.25),
        (2.75, -3.25),
        (-3.25, 2.75),
        (-2.5, 2.75),
        (-2, 2.75),
        (-1.5, 2.75),
        (-1, 2.75),
        (-0.5, 2.75),
        (0, 2.75),
        (0.5, 2.75),
        (1, 2.75),
        (1.5, 2.75),
        (3.25, 2.75),
        (-3.25, 2.25),
        (-2.75, 2),
        (2.75, 2),
        (3.25, 1.75),
        (-2.75, 1.5),
        (2.75, 1.5),
        (-3.25, 1.25),
        (-2.75, 1),
        (2.75, 1),
        (-3.25, 0.75),
        (3.25, 0.75),
        (-2.75, 0.5),
        (-3.25, 0.25),
        (3.25, 0.25),
        (-2.75, 0),
        (-3.25, -0.25),
        (3.25, -0.25),
        (-2.75, -0.5),
        (2.75, -0.5),
        (-3.25, -0.75),
        (3.25, -0.75),
        (-2.75, -1),
        (2.75, -1),
        (-3.25, -1.25),
        (3.25, -1.25),
        (2.75, -1.5),
        (-3.25, -1.75),
        (3.25, -1.75),
        (-2.75, -2),
        (2.75, -2)
    ]:
        yield "termination", cq.Workplane("XY", origin=(x, y, 0)).circle(.125).extrude(.02).val()
    for x, y, w, d in lands:
        land = box(x, y, 0, w, d, .14).edges("|Z").fillet(.017)
        body = body.cut(land)
        yield "termination", land.val()
    dot = cq.Workplane("XY", origin=(-size*.37, depth*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
