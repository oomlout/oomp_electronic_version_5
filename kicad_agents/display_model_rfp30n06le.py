"""RFP30N06LE, approximate TO-220AB display shape based on FQP30N06L Fig. 16. Straight part viewed face up, leads toward -Y."""
PART = "electronic_transistor_to_220_mosfet_n_channel_enhancement_mode_60_volt_onsemi_rfp30n06le"
PACKAGE = "rfp30n06le"
PAGE = 1
BOUNDS = [10., 28.78, 4.5]
MARKING = dict(policy="verified_literal", text="P30N06LE", physical_aspect=True,
               maximum_width_mm=6.25, maximum_height_mm=3.25,
               offset_x_mm=0, offset_y_mm=1.94)
INK = ("plastic", [.45, .4, .32], .46)
MATERIALS = {"termination": ("metal", [.74, .72, .70], .30),
             "coating": ("plastic", [.022, .021, .026], .40)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tab = box(0, 6.54, 0, 9.90, 15.70, 1.30)
    for s in (-1, 1):
        tab = tab.cut(box(4.95 * s, 13.24, 0, 1.2, 3.3, 1.30))
    hole = cq.Workplane("XY", origin=(0, 11.59, 0)).circle(1.80).extrude(1.30)
    yield "termination", tab.edges("|Z").fillet(.07).cut(hole).val()
    case = box(0, 3.29, 1.30, 10., 9.20, 3.20)
    yield "coating", case.edges("|Z").fillet(.25).edges(">Z").chamfer(.18).val()
    for x in (-2.54, 0, 2.54):
        shoulder = box(x, -2.54, 2.40, 1.52, 2.46, .525)
        step = box(x, -4.04, 2.40, 1.27, .54, .525)
        lead = box(x, -9.35, 2.40, .80, 10.08, .525).edges("|Z and <Y").chamfer(.18)
        yield "termination", shoulder.union(step).union(lead).edges("|Z").fillet(.04).val()
