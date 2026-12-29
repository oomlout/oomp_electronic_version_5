"""Apollo3 Blue BGA. Ambiq DS-A3-1p2p0 pp. 830–831 nominal stack."""
PART = "electronic_ic_microcontroller_32_bit_arm_cortex_m4f_1024_kb_flash_bga_81_ambiq_ama3b1kk_kbr_b0"
PACKAGE = "ambiq_ama3b1kk_kbr"
PAGE = 830
BOUNDS = [5., 5., .665]
MATERIALS = {"coating": ("plastic", [.023, .023, .032], .53),
             "substrate": ("plastic", [.012, .050, .033], .40),
             "index": ("plastic", [.34, .34, .33], .59),
             "termination": ("metal", [.71, .70, .68], .33)}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .515)).box(5., 5., .30).edges(">Z").fillet(.026)
    dot = cq.Workplane("XY", origin=(-2.2, 2.2, .663)).circle(.105).extrude(.002)
    yield "coating", body.cut(dot).val()
    yield "index", dot.val()
    yield "substrate", cq.Workplane("XY", origin=(0, 0, .26)).box(5., 5., .21).val()
    # Short conical bands keep all 81 solder balls inexpensive to tessellate.
    profile = [(0., 0.), (.052, 0.), (.096, .026), (.120, .064),
               (.125, .100), (.113, .155), (0., .155)]
    ball = cq.Workplane("XZ").polyline(profile).close().revolve().val()
    for row in range(9):
        for col in range(9):
            yield "termination", ball.translate(((col-4)*.5, (4-row)*.5, 0.))
