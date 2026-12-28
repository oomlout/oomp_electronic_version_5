"""ZOE-M8Q-0-10 S-LGA51. UBX-16008094 R10 figures 5 and 7."""
PART = "electronic_module_gnss_u_blox_zoe_m8q_0"
PACKAGE = "zoe_m8q_0"
PAGE = 29
BOUNDS = [4.5, 4.5, 1.]
MARKING = dict(policy="illustrative_literal", text="010\nZOEM8Q", physical_aspect=True,
               maximum_width_mm=3.12, maximum_height_mm=.58,
               text_regions_mm=[["010", .53, 1.61, 1.48, .58], ["ZOEM8Q", 0., .56, 3.12, .58]])
INK = ("plastic", [.52, .52, .49], .52)
MATERIALS = {"coating": ("plastic", [.028, .026, .025], .52),
             "substrate": ("plastic", [.025, .108, .043], .40),
             "termination": ("metal", [.68, .65, .6], .32),
             "pin_indicator": INK}


def solids():
    import cadquery as cq
    yield "substrate", cq.Workplane("XY", origin=(0, 0, .045)).box(4.5, 4.5, .16, centered=(True, True, False)).val()
    body = cq.Workplane("XY", origin=(0, 0, .205)).box(4.5, 4.5, .7945, centered=(True, True, False))
    yield "coating", body.edges("|Z").fillet(.042).edges(">Z").fillet(.035).val()
    for row, cols in enumerate(("123456789", "19", "1345679", "13469", "1379", "134679", "1345679", "19", "123456789")):
        for col in cols:
            yield "termination", cq.Workplane("XY", origin=((int(col)-5)*.5, (4-row)*.5, 0)).circle(.135).extrude(.045).val()
    for radius in (.345, .128):
        ring = cq.Workplane("XY", origin=(-1.56, 1.60, .9995)).circle(radius).circle(radius-.034)
        yield "pin_indicator", ring.extrude(.0005).val()
