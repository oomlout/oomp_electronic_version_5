"""PowerDI5 display geometry. Diodes DS30480 Rev. 17-2 pp. 1, 4 and C96109."""
PART = "electronic_diode_schottky_powerdi_5_diodes_incorporated_pds560_13"
PACKAGE = "powerdi_5"
BOUNDS = [6.51, 3.966, 1.10]
PAGE = 1
# KiCad large cathode land on left. Upright S560 has both anode pins above.
MARKING = dict(policy="verified_literal", text="S560", physical_aspect=True,
               maximum_width_mm=2.04, maximum_height_mm=.66,
               rotation_degrees=270, offset_x_mm=1.38)
INK = ("plastic", [.32, .30, .29], .56)
MATERIALS = {
    "coating": ("plastic", [.023, .023, .028], .47),
    "termination": ("metal", [.72, .70, .69], .38),
    "manufacturer_mark": INK,
}


def solids():
    import cadquery as cq

    # The widest section is at the leadframe. A1 is illustrative in 0 ... .05.
    seam = .381
    base = cq.Workplane("XY", origin=(0, 0, seam)).rect(5.37, 3.966)
    case = base.extrude(1.1-seam, taper=10)
    foot = cq.Workplane("XY", origin=(0, 0, seam)).rect(5.37, 3.966)
    case = case.union(foot.extrude(.025-seam, taper=5)).edges(">Z").fillet(.035)
    for y in (-.92, .92):
        pin = cq.Workplane("XY", origin=(2.83, y, 0)).box(
            .85, .89, seam, centered=(True, True, False)).edges("|Z").fillet(.018)
        case = case.cut(pin)
        yield "termination", pin.val()
    # E2 x D2 paddle with the wider b2 lead. Tip scallop is illustrative.
    tab = (cq.Workplane("XY").polyline([
        (-2.405, 1.527), (1.144, 1.527), (1.144, -1.527), (-2.405, -1.527),
        (-2.405, -.89), (-3.255, -.89), (-3.255, -.49), (-3.15, -.49),
        (-3.15, .49), (-3.255, .49), (-3.255, .89), (-2.405, .89)])
        .close().extrude(seam).edges("|Z").fillet(.018))
    yield "termination", tab.val()
    yield "coating", case.cut(tab).val()

    # Fixed manufacturer's code only. No example date or factory characters.
    arc = (cq.Workplane("XY", origin=(0, 0, 1.1)).moveTo(.37, .61)
           .lineTo(.37, .43).threePointArc((0, .10), (-.37, .43))
           .lineTo(-.37, .61).lineTo(-.30, .61).lineTo(-.30, .43)
           .threePointArc((0, .17), (.30, .43)).lineTo(.30, .61)
           .close().extrude(.0005))
    yield "manufacturer_mark", arc.val()
    for y in (-.20, -.61):
        for x in (-.22, .22):
            yield "manufacturer_mark", cq.Workplane("XY", origin=(x, y, 1.1)).box(
                .29, .07, .0005, centered=(True, True, False)).val()
