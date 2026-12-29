"""Amphenol 10171070 B sheet 2. Closed slider, bottom contacts, cable from -Y."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_24_pin_right_angle_bottom_contact_slide_lock_amphenol_sfv24r_1ste1hlf"
PACKAGE = "sfv24r_1ste1hlf"
BOUNDS = [17.5, 4.9, 1.8]
PAGE = 2
MATERIALS = {"coating": ("plastic", [.024, .024, .029], .39),
             "termination": ("metal", [.68, .66, .62], .26),
             "pin_indicator": ("plastic", [.011, .010, .012], .34)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = block(0, .7, .04, 15.9, 2.8, 1.76).edges("|Z").fillet(.06)
    shell = shell.cut(block(0, .26, .56, 12.7, 2.05, .95))
    for i in range(24):
        x = -5.75 + .5*i
        shell = shell.cut(block(x, -.64, 1.47, .24, .23, .45))
        yield "termination", block(x, 2.32, 0, .18, .96, .18).edges("|X").fillet(.04).val()
        yield "termination", block(x, .22, .56, .18, 1.8, .18).edges("|X").fillet(.055).val()
    for s in (-1, 1):
        shell = shell.cut(block(s*7.08, .51, 1.45, 1.45, 1.93, .43))
        tab = block(s*7.04, .53, 1.45, 1.22, 1.82, .19)
        tab = tab.union(block(s*7.96, 1.12, 1.45, .89, .64, .19))
        tab = tab.union(block(s*8.29, 1.12, .12, .2, .64, 1.4))
        yield "termination", tab.union(block(s*8.47, 1.12, 0, .56, .64, .19)).val()
    yield "coating", shell.val()
    slider = block(0, -1.4, .11, 17.5, 1.4, 1.59).edges("|Z").fillet(.115)
    slider = slider.cut(block(0, -1.4, .55, 12.7, 1.8, .48))
    slider = slider.cut(block(0, -1.37, 1.02, 12.72, 1.65, .8))
    blade = block(0, -.96, 1.09, 12.58, 1.93, .35).edges("<Y").fillet(.05)
    for s in (-1, 1):
        slider = slider.cut(block(s*7.72, -.81, .98, 1.1, .76, .83))
    yield "pin_indicator", slider.union(blade).union(block(0, -1.21, 1.12, 13.2, .4, .29)).val()
