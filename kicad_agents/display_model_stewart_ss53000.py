"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_hdmi_type_a_surface_mount_19_pin_right_angle_gold_stewart_connector_ss_53000_001"
PACKAGE = "stewart_ss53000"
BOUNDS = [16.2, 10.1, 8.13]
PAGE = 1
MATERIALS = {
    'ceramic': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'pin_indicator': ('metal', [0.94, 0.61, 0.185], 0.245),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    # Shell and spring apertures adapted from the 47151 display model.
    def shell_profile(inset, y, depth):
        r = 7.5 - inset
        top, base = 6.18 - inset, .63 + inset
        return (cq.Workplane("XZ", origin=(0,y,0))
                .polyline([(-r,top),(r,top),(r,base+1.22),(r-1.28,base),
                           (1.28-r,base),(-r,base+1.22)]).close().extrude(depth)
                .edges("|Y").fillet(.59 if not inset else .16))

    shell = shell_profile(0,4.45,9.5).cut(shell_profile(.50,4.6,9.85))
    for s in (-1,1):
        x = s*4.48
        shell = shell.cut(box(x,-1.28,5.4,2.2,4.2,1).edges("|Z").fillet(.25))
        shell = shell.cut(box(s*2.93,3.04,5.4,1.95,1.25,1))
        tab = box(x,-1.10,5.68,1.41,3.91,.46)
        yield "termination", tab.rotate((x,.85,5.68),(x+1,.85,5.68),6).val()
        for a, y in ((7.85,-1.53),(7.25,3.37)):
            stake = box(s*a,y,-1.95,.50,1.,4.26)
            yield "termination", stake.edges("|X and <Z").chamfer(.19).val()
        yield "termination", box(7.44*s,-1.53,1.92,1.12,1.,.50).val()
        yield "termination", box(s*7.25,1.07,.12,.50,5.8,2.12).val()
    yield "termination", shell.val()
    yield "ceramic", shell_profile(.52,4.45,2.51).val()
    yield "ceramic", box(0,3.41,.08,12.4,2.08,1.70).val()
    yield "ceramic", box(0,-1.12,2.90,10.82,6.45,1.1).edges("|Y").chamfer(.15).val()
    for i in range(19):
        x = 4.25 - .50*i
        z = 4.00 if not i%2 else 2.78
        yield "pin_indicator", box(x,-.96,z,.31,6.22,.12).edges("|X").fillet(.045).val()
        yield "termination", box(x,4.50,0,.20,1.1,.20).val()
