"""Vishay 91361 HVMDIP drawing 5974, formed leads. Linked drain on the left."""
PART = "electronic_transistor_hvmdip_4_mosfet_n_channel_enhancement_mode_100_volt_vishay_irfd110pbf"
PACKAGE = "hvmdip_4"
BOUNDS = [8., 4.90, 8.125]
PAGE = 1
MARKING = dict(policy="verified_literal", text="IRFD110", maximum_width_mm=2.95,
               maximum_height_mm=.58, physical_aspect=True, offset_y_mm=.94)
MATERIALS = {
    "coating": ("plastic", [.022, .022, .026], .45),
    "termination": ("metal", [.73, .72, .70], .32),
}


def solids():
    import cadquery as cq
    mould = cq.Workplane("XY", origin=(0, 0, 4.85)).rect(5.79, 4.64)
    for dz, w, d in ((1.96, 6.195, 4.90), (.50, 6.195, 4.90), (.815, 5.96, 4.72)):
        mould = mould.workplane(offset=dz).rect(w, d)
    yield "coating", mould.loft(ruled=True).val()
    # Stamped shoulders and narrow tails are shown at installed pitch.
    section = [(3.0975, 7.31), (4., 7.31), (4., 3.81), (3.62, 3.81),
               (3.62, 6.93), (3.0975, 6.93)]
    for a in (0, 180):
        for y in (-1.27, 1.27):
            lead = cq.Workplane("XZ", origin=(0, y+.505, 0)).polyline(section).close().extrude(1.01)
            lead = lead.edges("|Y and >X and >Z").fillet(.32)
            tail = cq.Workplane("XY", origin=(3.81, y, 0)).rect(.38, .55).extrude(3.81)
            yield "termination", lead.union(tail).rotate((0, 0, 0), (0, 0, 1), a).val()
    strap = cq.Workplane("XY", origin=(-3.81, 0, 3.81)).rect(.38, 1.53).extrude(2.83)
    yield "termination", strap.val()
