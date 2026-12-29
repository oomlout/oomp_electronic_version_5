"""Nordic nRF2401AG punch QFN, figure 3 at maximum height."""
PART = "electronic_ic_rf_2_4_ghz_transceiver_qfn_24_ep_5x5_nordic_semiconductor_nrf2401ag"
PACKAGE = "nrf2401ag"
PAGE = 5
BOUNDS = [5., 5., .9]
MARKING = dict(policy="verified_literal", text="NRF\n2401AG", physical_aspect=True,
               maximum_width_mm=3.31, maximum_height_mm=1.65, offset_y_mm=.36)
MATERIALS = {"coating": ("plastic", [.024, .025, .028], .51),
             "termination": ("metal", [.67, .65, .6], .31),
             "pin_indicator": ("plastic", [.62, .59, .54], .48)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .02)).rect(5., 5.).extrude(.88)
            .edges("|Z").chamfer(.19).edges(">Z").chamfer(.125))
    dot = cq.Workplane("XY", origin=(-1.79, 1.79, .88)).circle(.18).extrude(.02)
    yield "pin_indicator", dot.val()
    slug = (cq.Workplane("XY").rect(3.57, 3.57).extrude(.2)
            .edges("|Z and <X and >Y").chamfer(.21))
    yield "termination", slug.val()
    contacts = []
    for angle in (0, 90, 180, 270):
        for n in range(6):
            pin = (cq.Workplane("XY", origin=(-2.3, (n - 2.5) * .65, 0))
                   .rect(.4, .3).extrude(.2).edges("|Z and >X").fillet(.145)
                   .rotate((0, 0, 0), (0, 0, 1), angle))
            contacts.append(pin.val())
            yield "termination", pin.val()
    yield "coating", body.cut(slug).cut(dot).cut(cq.Compound.makeCompound(contacts)).val()
