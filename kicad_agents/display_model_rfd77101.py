"""Simblee v1.0. Top view matching pages 3 and 11, pin 1 upper left."""
PART = "electronic_module_bluetooth_low_energy_rf_digital_rfd77101"
PACKAGE = "rfd77101"
BOUNDS = [7., 10., 2.2]
PAGE = 13
MARKING = dict(policy="verified_literal", text="RF DIGITAL\nRFD77101", physical_aspect=True,
               maximum_width_mm=5.36, maximum_height_mm=1.77, rotation_degrees=270, offset_x_mm=1.44)
INK = ("plastic", [.37, .34, .27], .54)
MATERIALS = {
    "coating": ("plastic", [.022, .022, .025], .56),
    "substrate": ("plastic", [.028, .049, .04], .52),
    "termination": ("metal", [.73, .61, .34], .31),
}


def lands(pcb=False):
    side, bottom, length = (3.305, 4.79, 1.) if pcb else (3.15, 4.65, .7)
    for i in range(19):
        yield [i+1, -side, -4.5+i*.5, length, .25]
    for i in range(10):
        yield [20+i, (i-4.5)*.5, bottom, .25, length]
    for i in range(12):
        yield [30+i, side, 4.5-i*.5, length, .25]
    for n, x, y in [(42, -1, .49), (43, -1, 2.49), (44, 1, 2.49), (45, 1, .49)]:
        yield [n, x, y, 1.5, 1.5]


def solids():
    import cadquery as cq
    for n, x, y, w, d in lands():
        land = cq.Workplane("XY", origin=(x, -y, 0)).rect(w, d).extrude(.04)
        if n == 42:
            land = land.edges("|Z and <X and >Y").chamfer(.43)
        yield "termination", land.val()
    base = cq.Workplane("XY", origin=(0, 0, .04)).rect(7, 10).extrude(.34)
    yield "substrate", base.val()
    cap = cq.Workplane("XY", origin=(0, 0, .38)).rect(6.98, 9.98).extrude(1.82)
    yield "coating", cap.edges("|Z").fillet(.09).edges(">Z").fillet(.07).val()
