"""Fabrication checks that pin count alone cannot catch."""
import pytest
from kicad_agents import cad_custom as custom, kicad_sexpr as sx


def test_kls_202ce_t3_post_and_contact_positions():
    spec = custom.recipe("electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_shrouded_with_posts_kls_kls1_202ce_10_t3_b_r")
    fp = sx.parse(sx.document(custom.footprint(spec)))
    pads = sx.children(fp, "pad")
    position = lambda pad: tuple(map(float, sx.child(pad, "at")[1:3]))
    holes = [p for p in pads if p[2] == "np_thru_hole"]
    assert sorted(position(p) for p in holes) == [(-1.905, 0), (1.905, 0)]
    assert all(not p[1] and float(sx.value(p, "drill")) == 1. for p in holes)
    contacts = [p for p in pads if p[2] == "smd"]
    assert len(contacts) == 10
    for n in range(1, 11):
        pad, = [p for p in contacts if p[1] == str(n)]
        assert position(pad) == pytest.approx((((n - 1) // 2 - 2) * 1.27, 2. if n % 2 else -2.))
        assert list(map(float, sx.child(pad, "size")[1:])) == [.74, 2.60]


def test_mpm3610_keepout_excludes_copper_without_creating_nc_lands():
    spec = custom.recipe("electronic_ic_power_management_buck_module_qfn_20_monolithic_power_systems_mpm3610gqv_z")
    fp = sx.parse(sx.document(custom.footprint(spec)))
    assert {p[1] for p in sx.children(fp, "pad")} == {
        "1", "2", "3", "456", "789", "10", "11", "12", "13", "14", "15", "16", "17", "18"}
    zone, = sx.children(fp, "zone")
    assert sx.value(zone, "layer") == "F.Cu"
    rule = sx.child(zone, "keepout")
    assert all(sx.value(rule, k) == "not_allowed" for k in ("tracks", "vias", "pads", "copperpour"))
    for bad in ([0, -.575, 1.55, .79], [0, 3, 1, 1], [0, 0, 0, 1]):
        spec["footprint"]["front_copper_keepout"] = bad
        with pytest.raises(ValueError):
            custom.footprint(spec)


def test_gps_socket_stencil_is_flush_with_outer_edge_of_signal_lands():
    spec = custom.recipe("electronic_connector_fpc_0_5_mm_pitch_surface_mount_6_pin_right_angle_dual_contact_back_flip_hirose_fh34srj_6s_0_5sh_50")
    pads = sx.children(sx.parse(sx.document(custom.footprint(spec))), "pad")
    apertures = [p for p in pads if sx.child(p, "layers")[1:] == ["F.Paste"]]
    assert len(apertures) == 6
    for pin in range(1, 7):
        land, = [p for p in pads if p[1] == str(pin)]
        x = (3.5 - pin) * .5
        assert list(map(float, sx.child(land, "at")[1:3])) == [x, -1.55]
        stencil, = [p for p in apertures if float(sx.child(p, "at")[1]) == x]
        assert list(map(float, sx.child(stencil, "size")[1:])) == [.25, .65]
        assert float(sx.child(stencil, "at")[2]) - .65/2 == pytest.approx(-1.55 - .80/2)
    for shift in (0, -.076, .076):
        spec["footprint"]["paste_offset_y"] = shift
        with pytest.raises(ValueError, match="vertical paste shift"):
            custom.footprint(spec)


def test_sensor_pad_chamfer_and_outward_stencil_shift():
    spec = custom.recipe("electronic_ic_sensor_gas_voc_dfn_6_sensirion_sgp30_2_5k")
    for view, side in (("top", "top_left"), ("bottom", "top_right")):
        spec["footprint"]["view"] = view
        pads = sx.children(sx.parse(sx.document(custom.footprint(spec))), "pad")
        cut = [p for p in pads if sx.children(p, "chamfer")]
        assert len(cut) == 2
        assert all(sx.value(p, "chamfer") == side for p in cut)
        assert sorted(float(sx.value(p, "chamfer_ratio")) for p in cut) == pytest.approx([.2299251, .24])
        paste = [float(sx.child(p, "at")[1]) for p in pads if not p[1] and p not in cut]
        assert sorted(paste) == [-1.35]*3 + [1.35]*3
    spec["footprint"]["thermal"]["windows"][0][0] = .02
    with pytest.raises(ValueError, match="centred"):
        custom.footprint(spec)


def test_ball_grid_requires_explicit_a1_and_correct_index():
    mark = {"layer": "F.Fab", "dot": [-.7, -.7, .15]}
    args = (1, (-1, -1, 1, 1), [("A1", -.5, -.5), ("A2", .5, -.5)], [])
    with pytest.raises(ValueError, match="nearest pad 1"):
        custom.pin_one_dot(mark, *args)
    mark["pad"] = "A1"
    custom.pin_one_dot(mark, *args)
    with pytest.raises(ValueError, match="nearest pad A1"):
        custom.pin_one_dot(dict(mark, dot=[.7, -.7, .15]), *args)
    with pytest.raises(ValueError, match="ball A1"):
        custom.pin_one_dot(dict(mark, pad="A2"), *args)


def test_joined_drain_is_one_pad_and_its_extensions_reflect():
    key = "electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aonr21307"
    spec = custom.recipe(key)
    for view, sign in (("top", 1), ("bottom", -1)):
        spec["footprint"]["view"] = view
        fp = sx.parse(sx.document(custom.footprint(spec)))
        pads = sx.children(fp, "pad")
        assert len(pads) == 5
        drain, = (p for p in pads if p[1] == "5678")
        assert drain[2:4] == ["smd", "custom"]
        tabs = sx.children(sx.child(drain, "primitives"), "gr_rect")
        assert len(tabs) == 6
        x = sum(float(sx.child(tabs[0], field)[1]) for field in ("start", "end")) / 2
        assert x == pytest.approx(-.975 * sign)
        assert "F.Paste" in sx.child(drain, "layers")


def test_extensions_must_touch_only_their_own_anchor():
    draft = dict(id="drain", evidence="PO-00047", footprint=dict(
        view="top", body=[0, 0, 3, 3], margin=.25,
        pads=[[1, 0, 0, 1, 1], [2, 1.2, 0, .4, .4]]))
    for tabs, error in (({1: [[.7, 0, .2, .2]]}, "overlap the anchor"),
                        ({1: [[.7, 0, .8, .2]]}, "Touching"),
                        ({2: [[.72, 0, .82, .2]]}, "touches another land"),
                        ({3: [[0, 0, .2, .2]]}, "uniquely numbered")):
        draft["footprint"]["smd_extensions"] = tabs
        with pytest.raises(ValueError, match=error):
            custom.footprint(draft)


def test_rnm_separates_split_stencil_from_copper_and_applies_local_inset():
    draft = dict(id="rn", evidence="TI RNM0015A", footprint=dict(
        view="bottom", body=[0, 0, 2.5, 3], margin=.25, smd_mask_margin=.05,
        pads=[[1, -1.15, -.75, .6, .25], [10, .6, 0, 1.8, .35], [78, .525, 1.225, .85, .35]],
        smd_extensions={78: [[.275, 1.5, .35, .50], [.775, 1.5, .35, .50]]},
        smd_defined={10: dict(inset=.05, windows=[[.11, 0, .72, .25], [1.09, 0, .72, .25]]),
                     78: dict(inset=.05)}))
    pads = sx.children(sx.parse(sx.document(custom.footprint(draft))), "pad")
    signal, left, right, ground, rail = pads
    assert float(sx.value(signal, "solder_mask_margin")) == .05
    assert float(sx.value(ground, "solder_mask_margin")) == -.05
    assert "F.Paste" not in sx.child(ground, "layers")
    assert [float(sx.child(p, "at")[1]) for p in (left, right)] == [-.11, -1.09]
    assert all(sx.child(p, "layers")[1:] == ["F.Paste"] for p in (left, right))
    assert rail[3] == "custom" and float(sx.value(rail, "solder_paste_margin")) == -.05
    defined = draft["footprint"]["smd_defined"]
    for invalid in (dict(inset=.175), dict(inset=0), dict(inset=.05, windows=[]),
                    dict(inset=.05, windows=[[.11, 0, .8, .25]]),
                    dict(inset=.05, windows=[[.11, 0, .72, .25], [.4, 0, .3, .25]])):
        defined[10] = invalid
        with pytest.raises(ValueError):
            custom.footprint(draft)


def test_receiver_feed_is_not_a_solder_pad():
    key = "electronic_module_gps_globaltop_fgpmmopa6h"
    pads = sx.children(sx.parse(custom.footprint_path(key).read_text("utf8")), "pad")
    hole, = [p for p in pads if not p[1]]
    assert len(pads) == 21
    assert hole[2:4] == ["np_thru_hole", "circle"]
    assert list(map(float, sx.child(hole, "at")[1:])) == [.2, -.8]
    assert float(sx.value(hole, "drill")) == 1.2
    assert "F.Paste" not in sx.child(hole, "layers")


def test_battery_contact_is_bare_copper_without_stencil():
    draft = dict(id="clip", evidence="BAT-BLH-001", footprint=dict(
        view="top", body=[0, 0, 21.1, 15.3], margin=.5, contact_disc=2, common={1: 2},
        pads=[[1, -11.43, 0, 2.54, 5.08], [1, 11.43, 0, 2.54, 5.08], [2, 0, 0, 17.78, 17.78]]))
    fp = sx.parse(sx.document(custom.footprint(draft)))
    a, b, disc = sx.children(fp, "pad")
    assert all("F.Paste" in sx.child(p, "layers") for p in [a, b])
    assert disc[2:4] == ["smd", "circle"]
    assert sx.child(disc, "layers")[1:] == ["F.Cu", "F.Mask"]
    for invalid in ([2, 0, 0, 6, 8], [2, 0, 0, 6, 6, 4, 4], [3, 0, 0, 6, 6]):
        draft["footprint"]["pads"][-1] = invalid
        with pytest.raises(ValueError, match="contact disc|Contact disc"):
            custom.footprint(draft)
