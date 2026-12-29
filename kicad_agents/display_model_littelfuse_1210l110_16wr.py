"""Littelfuse 1210L110/16WR. Outline p. 4, code p. 1."""
PART = "electronic_fuse_1210_resettable_1_1_amp_16_volt_littelfuse_1210l110_16wr"
PACKAGE = "1210l110_16wr"
PAGE = 1
BOUNDS = [3.2, 2.5, 1.]
MARKING = dict(policy="verified_literal", text="HF", maximum_width_mm=1.51,
               maximum_height_mm=1.24, physical_aspect=True)
INK = ("plastic", [.92, .90, .84], .48)
MATERIALS = {"coating": ("plastic", [.097, .094, .096], .53),
             "laminate": ("plastic", [.20, .105, .069], .53),
             "termination": ("metal", [.72, .70, .69], .30)}


def solids():
    import cadquery as cq

    def sheet(x, z, width, thick):
        return cq.Workplane("XY", origin=(x, 0, z)).box(width, 2.5, thick, centered=(True, True, False))

    def cutout(x, radius):
        return cq.Workplane("XY", origin=(x, 0, -.02)).circle(radius).extrude(1.04)

    body = sheet(0, .033, 3.2, .934)
    yield "coating", sheet(0, .967, 2.2, .033).val()
    yield "coating", sheet(0, 0, 2.2, .033).val()
    for side in (-1, 1):
        x = 1.6*side
        body = body.cut(cutout(x, .323))
        rim = cutout(x, .323).intersect(sheet(0, 0, 3.2, 1.))
        for z in (0, .967):
            rim = rim.union(sheet(1.35*side, z, .5, .033))
        yield "termination", rim.cut(cutout(x, .30)).val()
    for z in (.26, .50, .74):
        band = sheet(0, z, 2.52, .026)
        body = body.cut(band)
        yield "laminate", band.val()
    yield "coating", body.val()
