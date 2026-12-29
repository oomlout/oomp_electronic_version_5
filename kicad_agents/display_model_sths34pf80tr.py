"""DS13916 rev 2 fig. 17. Top view. Offset IR aperture, open bottom vent."""
PART = "electronic_ic_sensor_infrared_presence_olga_10_stmicroelectronics_sths34pf80tr"
PACKAGE = "sths34pf80tr"
PAGE = 34
BOUNDS = [3.2, 4.2, 1.455]
MATERIALS = {
    "coating": ("metal", [.25, .245, .23], .48),
    "filter": ("metal", [.022, .018, .032], .14),
    "substrate": ("plastic", [.047, .041, .034], .53),
    "termination": ("metal", [.80, .51, .16], .37),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w, d, h, centered=(True,True,False))

    hole = cq.Workplane("XY", origin=(-1.11,-1.64,0)).circle(.05).extrude(.49)
    yield "substrate", box(0,0,.02,3.2,4.2,.41).cut(hole).val()
    for x in (-1.275,1.275):
        for y in (-1.,-.5,0.,.5,1.):
            yield "termination", box(x,y,0,.35,.25,.02).val()
    cap = box(0,0,.43,3.2,4.2,1.025).edges("|Z").fillet(.046)
    window = box(-.35,.85,1.245,1.5,1.5,.31).edges("|Z").fillet(.057)
    yield "coating", cap.cut(window).edges(">Z").fillet(.025).val()
    yield "filter", box(-.35,.85,1.245,1.49,1.49,.054).edges("|Z").fillet(.06).val()
