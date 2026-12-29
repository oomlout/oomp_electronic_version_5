"""AzureWave AW-CU488 Rev G p22, shield and antenna from SparkFun photo 01."""
PART = "electronic_module_wifi_bluetooth_azurewave_aw_cu488"
PACKAGE = "aw_cu488_lga150"
BOUNDS = [36., 18., 3.15]
PAGE = 22
MATERIALS = {
    "coating": ("plastic", [.019, .092, .069], .43),
    "substrate": ("plastic", [.51, .268, .062], .48),
    "termination": ("metal", [.81, .46, .11], .29),
    "shield": ("metal", [.52, .545, .566], .31),
    "sleeve": ("metal", [.68, .69, .72], .23),
    "insulator": ("plastic", [.79, .78, .74], .35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def ring(r, inner, z, h):
        return cq.Workplane("XY", origin=(-6.5, -6.7, z)).circle(r).circle(inner).extrude(h)

    for row in range(10):
        for col in range(15):
            yield "termination", cq.Workplane(
                "XY", origin=(17.1-1.8*col, -8.1+1.8*row, 0)).circle(.375).extrude(.025).val()
    yield "substrate", box(0, 0, .025, 36, 18, .95).val()
    yield "coating", box(4.125, 0, .975, 27.75, 18, .025).val()

    shield = box(3.52, 0, 1., 28.17, 17.22, 2.15)
    shield = shield.cut(box(-7.86, -6.65, .97, 10, 5.4, 2.35))
    yield "shield", shield.edges("|Z").fillet(.19).edges(">Z").fillet(.16).val()
    # Display outline of the stamped antenna. No RF trace design implied.
    antenna = [(-17.6, 6), (-16.2, 6), (-16.2, -7.2), (-11., -7.2),
               (-11., -8.5), (-17.6, -8.5)]
    yield "shield", cq.Workplane("XY", origin=(0, 0, .975)).polyline(antenna).close().extrude(2.03).edges(">Z").fillet(.09).val()
    yield "sleeve", box(-6.5, -6.7, 1, 2.85, 2.74, .31).val()
    yield "sleeve", ring(1.02, .88, 1.31, 1.).val()
    yield "insulator", ring(.88, .23, 1.31, .66).val()
    yield "termination", cq.Workplane("XY", origin=(-6.5, -6.7, 1.31)).circle(.23).extrude(.93).val()
