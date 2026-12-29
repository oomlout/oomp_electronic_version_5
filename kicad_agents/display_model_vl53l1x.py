"""VL53L1X after liner removal. KiCad optical LGA, ST pp. 25–27."""
from hashlib import sha256
from helper.three_d.kicad_step.step import locate_model

PART = "electronic_ic_sensor_time_of_flight_olga_12_stmicroelectronics_vl53l1cxv0fy_1"
PACKAGE = "vl53l1x_olga12"
BOUNDS = [4.9, 2.5, 1.57]
PAGE = 29
MATERIALS = {
    "substrate": ("plastic", [.023, .105, .064], .42),
    "coating": ("plastic", [.020, .019, .028], .32),
    "termination": ("metal", [.82, .58, .25], .24),
    "filter": ("metal", [.116, .081, .074], .17),
    "lens": ("metal", [.044, .083, .103], .10),
}


def solids():
    import cadquery as cq

    path = locate_model("Sensor_Distance.3dshapes/ST_VL53L1x.step")
    if sha256(path.read_bytes()).hexdigest() != "f7fa168a15eced7ebf116adea4f5a73426d97cbe3f6286ce8c1b389cef9cfdd9":
        raise ValueError("Recheck VL53L1X optics and pad roles")
    parts = [s.translate((0, 0, .01)) for s in cq.importers.importStep(str(path)).solids().vals()]
    if len(parts) != 18:
        raise ValueError("Expected six package solids and twelve pads")
    yield "substrate", parts[0]
    yield "coating", parts[1]
    # Represent the underlying apertures at the filter plane with alternate reflectance.
    for plate, lens in ((2, 4), (5, 3)):
        ring = parts[lens].translate((0, 0, .15))
        yield "filter", parts[plate].cut(parts[lens]).cut(ring)
        yield "lens", ring
    for pad in parts[6:]:
        yield "termination", pad
