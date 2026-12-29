"""CMA-4544PF-W upright. Two offset pins below the aluminium can."""
PART = "electronic_sensor_microphone_electret_9_7_mm_diameter_same_sky_cma_4544pf_w"
PACKAGE = "cma_4544pf_w"
BOUNDS = [9.70, 9.70, 9.00]
PAGE = 1
MATERIALS = {
    "can": ("metal", [.65, .67, .70], .30),
    "termination": ("metal", [.65, .61, .56], .33),
    "cloth": ("plastic", [.010, .011, .012], .81),
    "base": ("plastic", [.060, .054, .042], .46),
    "ground_mark": ("plastic", [.025, .22, .068], .44),
}


def solids():
    # Present the offset pins toward both cameras.
    for role, shape in _drawing_solids():
        yield role, shape.rotate((0, 0, 0), (0, 0, 1), 180)


def _drawing_solids():
    import cadquery as cq

    def disc(z, radius, height, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(height)

    shell = disc(4.50, 4.85, 4.5).edges().fillet(.34)
    shell = shell.cut(disc(8.89, 4.41, .16)).cut(disc(4.49, 4.30, .15))
    # Centre the circular mesh facets on both principal axes.
    yield "can", shell.rotate((0, 0, 0), (0, 0, 1), 90/126).val()
    yield "cloth", disc(8.89, 4.405, .095).edges(">Z").fillet(.037).val()
    base = disc(4.56, 4.29, .08)
    for side in (-1, 1):
        x = side*1.27
        pin = disc(0, .21, 4.64, x, 2).edges("<Z").fillet(.023)
        base = base.cut(pin)
        yield "termination", pin.val()
        yield "termination", disc(4.52, .81, .04, x, 2).cut(pin).val()
    yield "base", base.val()
    for angle in (0, 20, 40):
        trace = cq.Workplane("XY", origin=(-3.67, 0, 4.548)).box(1.15, .32, .018)
        yield "ground_mark", trace.rotate((0, 0, 0), (0, 0, 1), -angle).val()
