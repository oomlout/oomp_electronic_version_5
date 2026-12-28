"""QT154H2201 unlit with unfolded flex. Illustration only. See width conflict."""
PART = "electronic_display_tft_1_54_inch_240_x_240_pixel_22_pin_qin_tang_sheng_shi_qt154h2201"
PACKAGE = "qt154h2201"
BOUNDS = [31.52, 60.10, 1.72]
PAGE = 14
MATERIALS = {
    "ceramic": ("plastic", [.78, .78, .76], .44),
    "coating": ("plastic", [.002, .002, .003], .17),
    "lens": ("plastic", [.005, .007, .010], .10),
    "termination": ("metal", [.83, .47, .15], .32),
    "pin_indicator": ("plastic", [.51, .17, .009], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    def flat(points, z, height):
        return cq.Workplane("XY", origin=(0,0,z)).polyline(points).close().extrude(height)

    yield "ceramic", box(0,12.50,0,31.52,35.10,1.18).edges("|Z").fillet(.27).val()
    bezel = box(0,12.50,1.18,31.12,34.66,.54).edges("|Z").fillet(.24).edges(">Z").fillet(.09)
    window = box(0,13.95,1.66,28.32,28.32,.10)
    yield "coating", bezel.cut(window).val()
    yield "lens", box(0,13.95,1.66,28.32,28.32,.056).val()
    # 11.50 is illustrative. 10.01 in the drawing is less than the contact span.
    outline = [(-10.55,-5.05),(10.55,-5.05),(5.75,-15.10),(5.75,-30.05),
               (-5.75,-30.05),(-5.75,-15.10),(-7.12,-15.10),(-7.12,-12.25)]
    flex = flat(outline, .52, .14)
    lead = [(-12.1,-5.05),(-10.80,-5.05),(-10.80,-8.12),(-8.80,-8.12),
            (-7.,-9.),(-7.,-10.4),(-9.,-9.38),(-12.1,-9.38)]
    yield "pin_indicator", flex.union(flat(lead,.52,.14)).edges("|Z").fillet(.18).val()
    yield "coating", box(0,-28.30,.66,11.50,3.50,.14).val()
    yield "ceramic", box(0,-27.92,.80,11.50,.12,.008).val()
    for i in range(22):
        x = 5.25 - i*.50
        yield "termination", box(x,-28.30,.50,.30,3.50,.02).val()
        a = x*1.80
        trace = [(x-.035,-26.54),(x+.035,-26.54),(x+.035,-14.4),
                 (a+.035,-6.3),(a+.035,-5.1),(a-.035,-5.1),
                 (a-.035,-6.3),(x-.035,-14.4)]
        yield "termination", flat(trace,.66,.008).val()
