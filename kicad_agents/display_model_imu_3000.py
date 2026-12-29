"""InvenSense PS-IMU-3000A-00-01.1 pp. 44, 51. Dry centre pad."""
PART = "electronic_ic_sensor_gyroscope_3_axis_qfn_24_invensense_imu_3000"
PACKAGE = "imu_3000"
BOUNDS = [4, 4, 0.9]
PAGE = 51
MARKING = dict(policy="verified_literal", text="InvenSense\nIMU-3000", physical_aspect=True,
               maximum_width_mm=2.60, maximum_height_mm=.92, offset_y_mm=.30)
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

    size, _, height = BOUNDS
    body = box(0, 0, .02, size, size, height-.02).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(6):
        u = (i - 2.5) * .5
        for sign in (-1, 1):
            for x, y, w, d in ((sign*1.825, u, .35, .25), (u, sign*1.8, .25, .4)):
                land = box(x, y, 0, w, d, .2).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    pad = [(-1.50, -1.40), (1.50, -1.40), (1.50, 1.40), (-1.34, 1.40), (-1.50, 1.24)]
    yield "termination", cq.Workplane("XY").polyline(pad).close().extrude(.02).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
