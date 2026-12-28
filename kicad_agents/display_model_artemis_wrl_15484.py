"""SparkFun Artemis V1. Integration Guide 1p0p3 pp. 4–8, top photo WRL-15484 #3."""
PART = "electronic_module_bluetooth_low_energy_sparkfun_wrl_15484"
PACKAGE = "artemis_v1"
BOUNDS = [15.5, 10.5, 2.30]
PAGE = 4
MARKING = dict(policy="verified_literal", text="SparkFun Electronics\nFCC ID: 2ASW8-ART3MIS\nIC: 25186-ART3MIS\nModel: ArtemisV1",
               maximum_width_mm=9.95, maximum_height_mm=4.0, physical_aspect=True,
               offset_x_mm=-1.72, photograph_url="https://www.sparkfun.com/media/catalog/product/1/5/15484-SparkFun_Artemis_Module_-_Low_Power_Machine_Learning_BLE_Cortex-M4F-02.jpg?optimize=low&bg-color=255,255,255&fit=bounds&height=700&width=700&canvas=700:700")
MATERIALS = {
    "coating": ("metal", [.34, .33, .32], .42),
    "ceramic": ("plastic", [.37, .013, .011], .32),
    "termination": ("metal", [.82, .55, .19], .26),
    "pin_indicator": ("metal", [.72, .71, .69], .25),
    "lens": ("plastic", [.014, .16, .37], .28),
}


def lands():
    """Guide p. 5, top view in KiCad coordinates, centred on the PCB."""
    for n in range(1, 60):
        if n <= 21:
            yield [n, 4.0 - (n - 1) * .5, -4.5 if n % 2 else -3.7, .4, .6]
        elif n <= 38:
            yield [n, -7. if n % 2 or n in (22, 38) else -6.2,
                   -4.5 + (n - 21) * .5 if n not in (22, 38) else (-4.5 if n == 22 else 4.5),
                   .6, .6 if n in (22, 38) else .4]
        else:
            yield [n, -6. + (n - 39) * .5, 4.5 if n % 2 else 3.7, .4, .6]


def solids():
    import cadquery as cq

    def box(x, y, z, dx, dy, dz):
        return cq.Workplane("XY", origin=(x, y, z)).box(dx, dy, dz, centered=(True, True, False))

    for _, x, y, w, h in lands():
        yield "termination", box(x, -y, 0, w, h, .04).val()
    yield "ceramic", box(0, 0, .04, 15.50, 10.50, .64).edges("|Z").fillet(.10).val()
    # Shield and antenna locations scaled from the front photo. No internals.
    can = box(-1.72, 0, .68, 11.96, 9.84, 1.62)
    yield "coating", can.edges("|Z").fillet(.19).edges(">Z").fillet(.23).val()
    for y in (-4.25, 4.25):
        yield "pin_indicator", box(5.95, y, .68, 1.32, .62, 1.04).edges("|Z").fillet(.08).val()
    yield "lens", box(5.95, 0, .68, 1.15, 7.88, 1.03).edges("|Y").fillet(.06).val()
    yield "pin_indicator", box(4.77, 3.05, .68, 1., .46, .35).val()
