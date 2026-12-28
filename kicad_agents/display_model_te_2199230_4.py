"""TE drawing 2199230 Rev B3, sheets 1–3. Key E socket, display only."""
PART = "electronic_connector_m_2_0_5_mm_pitch_surface_mount_67_pin_right_angle_key_e_4_2_mm_height_gold_te_connectivity_2199230_4"
PACKAGE = "m2_e_2199230"
BOUNDS = [21.9, 8.70, 4.85]
PAGE = 1
MARKING = dict(policy="verified_literal", text="E", maximum_width_mm=.50, maximum_height_mm=.65,
               offset_x_mm=-10.15, rotation_degrees=180)
MATERIALS = {
    "coating": ("plastic", [.015, .018, .019], .28),
    "ceramic": ("plastic", [.008, .009, .009], .39),
    "termination": ("metal", [.78, .51, .17], .25),
    "pin_indicator": ("metal", [.67, .68, .69], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, dx, dy, dz):
        return cq.Workplane("XY", origin=(x, y, z)).box(dx, dy, dz, centered=(True, True, False))

    # Origin midway between the pegs. Insertion from -Y. Lower tongue
    # continues ahead of the top wall. Slot floor and centre from section view.
    shell = box(0, 2.0, .29, 21.9, 6.5, 3.91).edges("|Z").fillet(.12)
    shell = shell.edges(">Z").fillet(.12)
    tongue = box(0, -1.87, .30, 21.9, 1.26, 2.18)
    channel = box(0, -.43, 2.48, 20.15, 4.66, .92)
    yield "coating", shell.union(tongue).cut(channel).val()
    yield "ceramic", box(-2.625, .35, 2.48, 1.10, 3.10, .92).val()

    for x, radius in ((-10., .40), (10., .725)):
        post = (cq.Workplane("XY", origin=(x, 0, -.65)).circle(radius)
                .extrude(.94).edges("<Z").chamfer(.13))
        yield "coating", post.val()
    # Paired hold-downs are matte tin. Keep the unconnected solder pegs
    # visually distinct from the gold-flash signal tails.
    for x in (-10.35, 10.35):
        pad = box(x, 4.50, 0, 1., 2.70, .15)
        riser = box(x, 5.31, .09, .9, .14, .98)
        yield "pin_indicator", pad.union(riser).val()

    # 34 odd terminals at rear, 33 even terminals at front. No contacts 24–31.
    for i in (*range(1, 24), *range(32, 76)):
        x = (i - 38) * .25
        rear = i % 2
        y = 5.35 if rear else -2.35
        toe = 5.85 if rear else -2.85
        foot = box(x, (toe + y)/2, 0, .15, .50, .11)
        knee = box(x, y, .05, .15, .12, .82)
        elbow = box(x, y - .12 if rear else y + .12, .77, .15, .30, .12)
        yield "termination", foot.union(knee).union(elbow).val()
        # Contact profiles are indicative. Stagger on the drawing's 0.5 mm grid.
        z = 3.28 if rear else 2.48
        yield "termination", box(x, .10 if rear else -.32, z, .15, 2.8 if rear else 3.8, .12).edges("|X").fillet(.045).val()
