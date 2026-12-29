"""Molex Easy-On 502250-5191. See SD-502250-003."""
from hashlib import sha256
from helper.three_d.kicad_step.step import locate_model

PART = "electronic_connector_fpc_0_3_mm_pitch_surface_mount_51_pin_right_angle_dual_contact_back_flip_molex_502250_5191"
PACKAGE = "molex5022505191"
BOUNDS = [4.19, 17.1, .9]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.82, .776, .6], .4),
    "actuator": ("plastic", [.018, .017, .022], .37),
    "termination": ("metal", [.9, .56, .16], .29),
}


def solids():
    import cadquery as cq

    path = locate_model("Connector_FFC-FPC.3dshapes/Molex_502250-5191_2Rows-51Pins-1MP_P0.60mm_Horizontal.step")
    if sha256(path.read_bytes()).hexdigest() != "e42bc32c92a812282255c71bb9821950ed11b22eb4d973cba70eac3415caeb88":
        raise ValueError("Review 502250-5191 shell and terminal splits")
    part = cq.importers.importStep(str(path)).solids().val().translate((-.3775, 0, 0))
    lever = cq.Workplane("XY", origin=(.68, 0, .14)).box(2, 15.53, .9, centered=(False, True, False)).val()
    pads = cq.Workplane("XY", origin=(0, 0, -.1)).box(5, 18, .119, centered=(True, True, False)).val()
    yield "actuator", part.intersect(lever)
    yield "termination", part.intersect(pads)
    yield "coating", part.cut(lever).cut(pads)
    for i in range(51):
        y = 7.5 - .3*i
        x = -.55 if i % 2 else -1.5
        yield "termination", cq.Workplane("XY", origin=(x, y, .286)).box(.46, .12, .012).val()
