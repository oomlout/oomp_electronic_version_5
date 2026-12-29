"""Everlight IR333C/H0/L10, straight leads, minimum lead lengths. Cathode right."""
PART = "electronic_led_5_mm_infrared_940nm_water_clear_everlight_ir333c_h0_l10"
PACKAGE = "everlight_ir333c_h0_l10"
BOUNDS = [5.45, 5.9, 33.6]
PAGE = 5
MATERIALS = {"lens": ("lens", [.88, .91, .93], .12),
             "termination": ("metal", [.70, .69, .67], .27),
             "die": ("plastic", [.11, .08, .13], .30)}


def solids():
    import cadquery as cq

    base = 25

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Split at the cardinal points to preserve flange extents when meshed.
    rim = cq.Workplane("XY", origin=(0, 0, base)).circle(2.95).extrude(1.)
    q = rim.intersect(box(2., 2., base - .1, 4., 4., 1.2)).val()
    half = q.fuse(q.mirror("YZ")).cut(box(3., 0, base - .1, 1., 7., 1.2).val())
    barrel = cq.Workplane("XY", origin=(0, 0, base + 1.)).circle(2.5).extrude(5.1)
    dome = cq.Solid.makeSphere(2.5, (0, 0, base + 6.1), (0, 0, 1), 0, 90)
    yield "lens", half.fuse(half.mirror("XZ"), barrel.val(), dome)
    for x, z in ((-1.27, 0.), (1.27, 1.)):
        lead = box(x, 0, z, .5, .4, base + 3.7 - z)
        yield "termination", lead.edges("|Z").fillet(.02).val()
    yield "termination", box(.61, 0, base + 3.5, 1.8, .48, .32).val()
    yield "termination", cq.Solid.makeCone(.32, .77, .54, (0, 0, base + 3.82))
    yield "die", box(0, 0, base + 4.36, .4, .4, .07).val()
