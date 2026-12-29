"""ROHM RPI-1031, dimensions on page 1. Top view pin 1 at upper right."""
PART = "electronic_sensor_tilt_optical_lga_6_rohm_rpi_1031"
PACKAGE = "rpi_1031"
BOUNDS = [3.9, 3.9, 2.4]
PAGE = 1
MATERIALS = {
    "housing": ("plastic", [.018, .016, .021], .42),
    "coating": ("plastic", [.81, .78, .68], .41),
    "pin_indicator": ("plastic", [.012, .011, .014], .49),
    "termination": ("metal", [.74, .72, .70], .29),
}


def solids():
    import cadquery as cq

    def base(z):
        return cq.Workplane("XY", origin=(0, 0, z)).rect(3.9, 3.9)

    lid = base(2.12).extrude(.28).edges("|Z").fillet(.04).edges(">Z").fillet(.024)
    index = cq.Workplane("XY", origin=(1.15, 1.15, 2.39)).circle(.18).extrude(.01)
    yield "coating", lid.cut(index).val()
    yield "pin_indicator", index.val()
    body = base(.03).extrude(2.09).edges("|Z").fillet(.04)
    pocket = cq.Workplane("XY", origin=(0, -.65, 0)).circle(.4).extrude(.11)
    yield "housing", body.cut(pocket).val()
    for x in (-1.175, 1.175):
        for y in (-1.4, 0, 1.4):
            yield "termination", cq.Workplane("XY", origin=(x, y, 0)).rect(1.35, .9).extrude(.03).val()
