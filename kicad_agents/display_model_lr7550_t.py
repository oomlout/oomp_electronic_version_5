"""LORY LR75XX SOT23-3L, drawing p.12 in KiCad axes."""
PART = "electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_23_3_lory_semiconductor_lr7550_t"
PACKAGE = "lr7550_t"
PAGE = 12
BOUNDS = [2.8, 2.9, 1.1]
MARKING = dict(policy="verified_literal", text="LR50B", rotation_degrees=270,
               maximum_width_mm=1.88, maximum_height_mm=.48)
MATERIALS = {"coating": ("plastic", [.025, .025, .026], .46),
             "termination": ("metal", [.70, .69, .67], .25)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .09)).rect(1.28, 2.78)
            .workplane(offset=.46).rect(1.4, 2.90)
            .workplane(offset=.55).rect(1.27, 2.77).loft(ruled=True))
    yield "coating", body.edges().fillet(.032).val()
    outline = [(.66, .64), (.91, .64), (1.07, .17), (1.40, .17),
               (1.40, 0), (.95, 0), (.79, .47), (.66, .47)]
    for side, y in ((-1, .95), (-1, -.95), (1, 0)):
        lead = (cq.Workplane("XZ", origin=(0, y+.185, 0))
                .polyline([(side*x, z) for x, z in outline]).close().extrude(.37))
        yield "termination", lead.edges("|Y").fillet(.046).val()