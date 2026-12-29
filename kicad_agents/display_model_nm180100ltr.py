"""NM180100LTR shielded module, nominal envelope per Rev A.5 Fig. 3."""
PART = "electronic_module_lora_bluetooth_low_energy_northern_mechatronics_nm180100ltr"
PACKAGE = "lga81_nm180100"
PAGE = 19
BOUNDS = [12.8, 12.8, 2.4]
MARKING = dict(policy="verified_literal", text="NM180100", physical_aspect=True,
               maximum_width_mm=5.4, maximum_height_mm=.88,
               offset_x_mm=-1.55, offset_y_mm=.36)
INK = ("plastic", [.74, .72, .64], .48)
MATERIALS = {
    "coating": ("metal", [.52, .51, .48], .39),
    "termination": ("metal", [.88, .61, .20], .25),
    "laminate": ("plastic", [.091, .067, .041], .46),
    "mask": ("plastic", [.025, .03, .034], .37),
}


def solids():
    import cadquery as cq

    def square(width, z, height):
        return cq.Workplane("XY", origin=(0, 0, z)).box(
            width, width, height, centered=(True, True, False))

    for i in range(-4, 5):
        for j in range(-4, 5):
            land = square(.70, 0, .035).translate((1.35*i, 1.35*j, 0))
            yield "termination", land.val()
    yield "mask", square(12.8, .035, .035).val()
    yield "laminate", square(12.8, .07, .69).val()
    yield "mask", square(12.8, .76, .04).val()
    shield = square(12.18, .80, 1.60).edges("|Z").fillet(.34).edges(">Z").fillet(.30)
    cavity = square(11.88, .75, 1.50).edges("|Z").fillet(.19).edges(">Z").fillet(.15)
    shield = shield.cut(cavity)
    for x, y in ((-4.7, 4.7), (4.7, 4.7), (-4.7, -4.7), (4.7, -4.7)):
        radius = .47 if x < 0 and y > 0 else .26
        shield = shield.cut(cq.Workplane("XY", origin=(x, y, 2.2)).circle(radius).extrude(.3))
    yield "coating", shield.val()
