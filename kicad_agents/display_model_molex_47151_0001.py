"""SD-47151-001 sheets 1, 6. Mating face towards −Y. Units mm."""
PART = "electronic_connector_hdmi_type_a_surface_mount_19_pin_right_angle_gold_molex_47151_0001"
PACKAGE = "molex_47151_0001"
BOUNDS = [15., 12.15, 8.38]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.010, .012, .014], .38),
    "termination": ("metal", [.58, .57, .54], .25),
    "pin_indicator": ("metal", [.89, .57, .16], .20),
    "lens": ("plastic", [.038, .040, .045], .38),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # A folded nickel shell with chamfered lower sides.
    def front(inset, y, depth):
        r = 7.5 - inset
        top, base = 6.18 - inset, 1.63 + inset
        return (cq.Workplane("XZ", origin=(0,y,0))
                .polyline([(-r,top),(r,top),(r,base+1.16),(r-1.25,base),
                           (1.25-r,base),(-r,base+1.16)]).close().extrude(depth)
                .edges("|Y").fillet(.36 if not inset else .15))

    shell = front(0,5.425,11.5).cut(front(.25,5.50,11.7))
    for s in (-1,1):
        x = s*4.93
        shell = shell.cut(box(x,-1.52,5.73,2.18,4.46,.75).edges("|Z").fillet(.3))
        shell = shell.cut(box(s*2.35,1.4,5.73,1.87,1.17,.7))
        tab = box(x,.67,5.93,1.35,3.85,.25).translate((0,-1.925,0))
        yield "termination", tab.rotate((x,.67,5.93),(x+1,.67,5.93),6).val()
        for y, w, depth in ((-1.485,1.,1.80),(4.475,2.,2.20)):
            stake = box(7.25*s,y,-depth,.50,w,depth+2.80)
            yield "termination", stake.edges("|X and <Z").fillet(.19).val()
        yield "termination", box(s*7.25,.10,.40,.50,10.44,2.32).val()
    yield "termination", shell.val()
    yield "ceramic", front(.29,5.40,3.10).val()
    yield "ceramic", box(0,4.12,.25,12.4,2.52,1.70).val()
    tongue = box(0,-1.12,3.30,10.82,6.84,1.10).edges("|Y").chamfer(.15)
    yield "ceramic", tongue.val()
    for i in range(19):
        x = 4.5 - .50*i
        z = 4.40 if not i%2 else 3.18
        yield "pin_indicator", box(x,-.96,z,.31,6.5,.12).edges("|X").fillet(.045).val()
        yield "termination", box(x,5.38,0,.22,1.39,.25).edges("|X and >Y").fillet(.06).val()
    # Moulded series digits on the front insulator, not a printed roof legend.
    legend = cq.Workplane("XZ", origin=(-1.3,2.30,2.50)).text(
        "47151", .81, .065, font="Arial", kind="bold", combine=False)
    for character in legend.solids().vals():
        yield "lens", character
