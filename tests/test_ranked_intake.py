"""Offline regression checks using temporary queues and browser file fixtures."""
import json
from pathlib import Path

import pytest
import yaml

from kicad_agents import ranked_evidence as evidence
from kicad_agents import ranked_intake as intake


@pytest.fixture
def drawing(tmp_path):
    fitz = pytest.importorskip("pymupdf")
    path = tmp_path / "download.pdf"
    with fitz.open() as pdf:
        pdf.new_page()
        pdf.save(path)
    return path


URL = "https://example.org/data.pdf"
LISTING = "https://example.org/order"


@pytest.mark.parametrize("order,digest", evidence._FOUR_UCON_PDFS.items())
def test_legacy_4ucon_provenance_is_pinned(order, digest):
    base = "http://www.4uconnector.com/online/"
    listing = base + "SearchPro.asp?FormName=ProSearch&FormAction=search&s_GroupNo=&sample=0&s_keyword=" + order
    url = base + f"object/4udrawing/{order}.pdf"
    check = evidence._check_pdf_sources
    check(order, listing, url, digest)
    for args in [(order, listing, url, "0" * 64), (order, listing + "&other", url, digest),
                 ("00000", listing, url, digest), (order, listing, url + "?token=x", digest)]:
        with pytest.raises(ValueError):
            check(*args)
    with pytest.raises(ValueError):
        evidence._check_url(url)


def test_pdf_repeat_and_reuse(tmp_path, drawing):
    stage = tmp_path / "one"
    first = evidence.stage_pdf(stage, drawing, "A", LISTING, URL)
    assert first["pages"] == 1
    assert evidence.stage_pdf(stage, drawing, "A", LISTING, URL) == first
    with pytest.raises(FileExistsError):
        evidence.stage_pdf(stage, drawing, "B", LISTING, URL)
    second = evidence.stage_pdf(tmp_path / "two", drawing, "B", LISTING + "2",
                                reuse=stage / "capture.json", root=tmp_path)
    assert second["heading"] == "B"
    assert second["reused_from"] == "one/capture.json"
    assert second["source_url"] == URL
    assert second["captured_utc"] == first["captured_utc"]
    assert second["sha256"] == first["sha256"]
    drawing.write_bytes(drawing.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="differs"):
        evidence.stage_pdf(tmp_path / "three", drawing, "C", LISTING,
                           reuse=stage / "capture.json", root=tmp_path)


def test_reuse_original_yaml_receipt(tmp_path, drawing):
    old = evidence.stage_pdf(tmp_path / "old", drawing, "A", LISTING, URL)
    old.pop("pages")
    old["acquisition_method"] = "chrome_browser_download"
    receipt = tmp_path / "capture.yaml"
    receipt.write_text(yaml.safe_dump(old), encoding="utf8")
    def reuse():
        return evidence.stage_pdf(tmp_path / "new", drawing, "B", LISTING + "2",
                                  reuse=receipt, root=tmp_path)
    record = reuse()
    assert record["pages"] == 1 and record["reused_from"] == "capture.yaml"
    assert record["acquisition_method"] == old["acquisition_method"]
    assert record["captured_utc"] == old["captured_utc"]
    for changes in ({"pages": 2}, {"sha256": "0" * 64}, {"acquisition_method": ""}):
        receipt.write_text(yaml.safe_dump(old | changes), encoding="utf8")
        with pytest.raises(ValueError):
            reuse()


@pytest.mark.parametrize("content", [b"<html>PDF viewer</html>", b"%PDF-1.4 truncated"])
def test_no_html_or_incomplete_pdf(tmp_path, content):
    pytest.importorskip("pymupdf")
    path = tmp_path / "wrapped.pdf"
    path.write_bytes(content)
    with pytest.raises(ValueError):
        evidence.stage_pdf(tmp_path / "stage", path, "A", LISTING, URL)
    assert not (tmp_path / "stage").exists()


def test_no_metadata_overwrite_or_partial_attach(tmp_path, drawing, monkeypatch):
    import zcode_part_details
    stage, folder = tmp_path / "one", tmp_path / "evidence"
    evidence.stage_pdf(stage, drawing, "A", LISTING, URL)
    part = dict(part_number_manufacturer="B", product_url=LISTING, datasheet_url=URL)
    monkeypatch.setattr(zcode_part_details, "read_definition", lambda _: part)
    record = tmp_path / "working.yaml"
    with pytest.raises(ValueError):
        evidence.attach_pdf(stage, folder, record)
    assert not folder.exists()
    part["part_number_manufacturer"] = "A"
    folder.mkdir()
    (folder / "datasheet.json").write_text("{}")
    with pytest.raises(FileExistsError):
        evidence.attach_pdf(stage, folder, record)
    assert not (tmp_path / "datsheet.pdf").exists()
    evidence.attach_pdf(stage, tmp_path / "new", record)
    assert (tmp_path / "datsheet.pdf").read_bytes() == drawing.read_bytes()


def test_empty_full_page_screenshot_never_enters_evidence(tmp_path):
    image = pytest.importorskip("PIL.Image")
    path = tmp_path / "drawing.jpg"
    capture = image.new("RGB", (320, 180), (14, 14, 14))
    capture.putpixel((5, 5), (20, 20, 20))
    capture.save(path)
    target = tmp_path / "evidence"
    with pytest.raises(ValueError, match="Nearly blank screenshot"):
        evidence.photo(target, path, "pinout", URL, screenshot=True)
    assert not target.exists()
    capture.paste((255, 255, 255), (80, 40, 240, 140))
    capture.save(path)
    assert evidence.photo(target, path, "pinout", URL, screenshot=True)["file"] == "pinout.jpg"


def test_direct_photo_with_no_prior_screenshot(tmp_path):
    image = pytest.importorskip("PIL.Image")
    path = tmp_path / "export.bin"
    image.new("RGB", (10, 15)).save(path, "PNG")
    target = tmp_path / "evidence"
    result = evidence.photo(target, path, "photo", URL)
    assert result["file"] == "photo.png"
    assert result["height_px"] == 15
    assert (target / "photo.png").read_bytes() == path.read_bytes()
    assert evidence.photo(target, path, "photo", URL) == result
    with pytest.raises(FileExistsError):
        evidence.photo(target, path, "photo", URL + "?other")


def test_all_archived_placements_are_readable():
    for name in ("next_300", "301_600"):
        folder = intake.ROOT / "queue" / name
        jobs = intake.load_jobs(folder)
        totals = intake.summary(jobs)
        assert len(jobs) == 300
        assert totals["placements"] == (1511 if name == "next_300" else 887)
        assert all(len(intake.brief(job, folder, True)["sites"]) == job[0]["placements"] for job in jobs.values())
    assert len(intake.brief(jobs[301], folder)["layouts"]) > 1
    jobs[571][2][0][0]["eagle_identity"] = "review"
    assert "eagle_identity=review" in str(intake.brief(jobs[571], folder)["warnings"])
    diode = intake.brief(jobs[565], folder, True)
    assert [row[:3] for row in diode["sites"][0][-1]][:2] == [["A1", ["A"], "N$25"], ["A2", ["A"], "N$25"]]


def test_new_queue_has_distinct_placements_and_complete_source_briefs():
    seen = set()
    for name in ("next_300", "301_600", "601_1100"):
        folder = intake.ROOT / "queue" / name
        jobs = intake.load_jobs(folder)
        for _, _, sites in jobs.values():
            for audit, _ in sites:
                site = (audit["board"], audit["reference"])
                assert site not in seen
                seen.add(site)
    assert set(jobs) == set(range(601, 1101))
    assert intake.summary(jobs)["placements"] == 1132
    for job in jobs.values():
        assert len(intake.brief(job, folder, True)["sites"]) == job[0]["placements"]


def test_swapped_reference_not_hidden_by_equal_counts(tmp_path):
    item = dict(rank=1, component="demo", placements=1, where_used={"board": ["R1"]})
    data = dict(components=[item], evidence={"board": {"references": {"R1": {"rank": 1}}}})
    (tmp_path / "oomp_demo_full.json").write_text(json.dumps(data))
    (tmp_path / "progress.csv").write_text("rank,component,placements\n1,demo,1\n")
    (tmp_path / "references.csv").write_text("rank,board,reference\n1,board,R2\n")
    with pytest.raises(ValueError, match="placement"):
        intake.load_jobs(tmp_path)


def test_summary_counts_explicit_review_holds_once_and_ignores_signal_names():
    notes = ["Hold assembly. Hold for fit.", "Candidate only. Hold 2.5 mm sites.",
             "Hold SWCH-14139 for review.", "Hold. Check polarity.", "RF HOLD.",
             "Verify WP and HOLD bias.", "Hold PDN low during reset."]
    jobs = {i: ({}, dict(status="scene prepared", order="part", assembly=note,
                         policy="unmarked_illustration", footprint="", model=""), [])
            for i, note in enumerate(notes)}
    assert intake.summary(jobs)["explicit assembly holds"] == 5


def test_tactile_template_requires_exact_footprint_and_native_dimensions(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_switch_tactile_surface_mount_ck_kmr231nglfs"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template="electronic_switch_tactile_surface_mount_ck_kmr221nglfs",
                 model="Button_Switch_SMD.3dshapes/SW_Push_1P1T_NO_CK_KMR2.step",
                 bounds_mm=[4.6, 2.8, 1.9], page=2, marking=dict(policy="unmarked_illustration", text=""))
    assert step_recipe.build(draft, recipes) == (key, recipes[key])
    for bad in [dict(bounds_mm=[4.6, 2.8, 2.5]), dict(model="Button_Switch_SMD.3dshapes/other.step"),
                dict(marking=dict(policy="verified_literal", text="KMR231"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)
    recipes[draft["template"]]["model"]["expected_bounds_mm"] = [4.6, 3.2, 1.9]
    with pytest.raises(ValueError, match="switch dimensions"):
        step_recipe.build(draft, recipes)


def test_b3s_first_use_keeps_native_switch_and_ivory_plunger(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe
    from helper.three_d.kicad_step import step

    key = "electronic_switch_tactile_surface_mount_omron_b3s_1000"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, model="Button_Switch_SMD.3dshapes/SW_SPST_B3S-1000.step",
                 bounds_mm=[9., 6.6, 4.3], page=2, reviewed_step_sha256="0316d6e13bff90dd0e5e6f86dc10440c73ba52f7693f75e74be603ab11036f2b",
                 marking=dict(policy="unmarked_illustration", text=""))
    for bad in [dict(bounds_mm=[9., 6.6, 4.5]), dict(native_height_mm=4.3),
                dict(reviewed_step_sha256="0" * 64), dict(page=1),
                dict(model=draft["model"].replace("1000", "1100"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)
    # Exercise the real material map without needing KiCad installed.
    header = b"Copyright (C) 2025, KiCAD\nCC-BY-SA 4.0 with the following exception\nENDSEC;"
    from types import SimpleNamespace
    monkeypatch.setattr(step, "locate_model", lambda _: SimpleNamespace(read_bytes=lambda: header))
    digest = step_recipe.sha256
    monkeypatch.setattr(step_recipe, "sha256", lambda b: (
        SimpleNamespace(hexdigest=lambda: draft["reviewed_step_sha256"]) if b == header else digest(b)))
    assert step_recipe.build(draft, recipes) == (key, recipes[key])
    assert recipes[key]["model"]["role_by_source_colour"]["0.895,0.891,0.813"] == "ceramic"


def test_legacy_lcsc_receipt_requires_exact_product_selector():
    import runpy
    check = runpy.run_path(str(intake.ROOT / "queue/project_candidates_2026_12_26/verify.py"))["reviewed_urls"]
    row = json.loads((intake.ROOT / "queue/601_1100/evidence/642/datasheet.json").read_bytes())
    row["family_sheet_listing"] = ""
    part = {"part_number_jlcpcb": "C150492"}
    assert check(row, part)
    assert not check(row, {"part_number_jlcpcb": "C15"})
    for field in ("listing", "source_url", "family_sheet_listing"):
        assert not check({**row, field: row[field] + "?extra=1"}, part)
    assert not check({**row, "source_url": row["source_url"].replace("lcsc.com", "example.org")}, part)


def test_ee2_double_coil_rejects_wrong_geometry_or_legend(monkeypatch):
    import importlib.util
    queue = intake.ROOT / "queue/301_600"
    monkeypatch.syspath_prepend(str(queue))
    spec = importlib.util.spec_from_file_location("relay_step", queue / "step_recipe.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    key, = [k for k, v in recipes.items() if v.get("represented_mpn") == "EE2-3TNUH-L"]
    recipe = recipes[key]
    model = recipe["model"]
    draft = dict(id=key, model=model["relative_path"], bounds_mm=[7.5, 15, 10], page=11,
                 marking=dict(policy="illustrative_literal", text="EE2-3TNUH"),
                 reviewed_step_sha256=model["sha256"])
    # Offline tests run without the KiCad model tree. The finish check reads the actual STEP.
    monkeypatch.setattr(module, "reviewed_model", lambda *_: model)
    assert module.build(draft, recipes) == (key, recipe)
    for delta in [dict(bounds_mm=[15, 7.5, 10]), dict(native_height_mm=10),
                  dict(marking=dict(policy="verified_literal", text="EE2-3NUH")),
                  dict(reviewed_step_sha256="0" * 64)]:
        with pytest.raises(ValueError):
            module.build(draft | delta, recipes)


def test_step_draft_matches_reviewed_part_and_strips_donor_fields(monkeypatch):
    import importlib.util
    queue = intake.ROOT / "queue/301_600"
    monkeypatch.syspath_prepend(str(queue))
    spec = importlib.util.spec_from_file_location("ic_step", queue / "step_recipe.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = yaml.safe_load((queue / "example_so8.yaml").read_bytes())
    donor = recipes[draft["template"]]
    donor["model"]["display_scale_xyz"] = [1, 1, .5]
    key, result = module.build(draft, recipes)
    assert result == recipes[key]
    assert "display_scale_xyz" not in result["model"]
    assert donor["marking"]["text"] != result["marking"]["text"]
    assert donor["marking"]["evidence"] != result["marking"]["evidence"]
    # An unrelated label must never propagate from a donor with matching geometry.
    donor["package"] = "unrelated_package"
    _, corrected = module.build(draft, {draft["template"]: donor})
    assert corrected["package"] == "soic_8"
    for bad in [dict(bounds_mm=[6, 4.9, 3]), dict(model="wrong.step"),
                dict(marking={"policy": "unmarked_illustration", "text": "A"})]:
        with pytest.raises(ValueError):
            module.build({**draft, **bad}, recipes)


def test_0402_mlcc_draft_uses_target_evidence_and_unscaled_geometry(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_0402_56_pico_farad_kemet_c0402c560j5gactu"
    donor = "electronic_capacitor_0402_100_pico_farad"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=donor, model=recipes[donor]["model"]["relative_path"],
                 bounds_mm=[1., .5, .5], page=1, marking=dict(policy="unmarked_illustration", text=""))
    target, recipe = step_recipe.build(draft, recipes)
    assert (target, recipe) == (key, recipes[key])
    assert recipe["represented_mpn"] == "C0402C560J5GACTU"
    assert key in recipe["marking"]["evidence"]["file"]
    assert recipe["model"] == recipes[donor]["model"]
    for bad in [dict(bounds_mm=[1., .5, .55]), dict(model="C_0603.step"),
                dict(marking=dict(policy="verified_literal", text="560"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)


def test_cus08f30_uses_usc_geometry_with_its_own_marking_and_evidence(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_diode_schottky_sod_323_toshiba_cus08f30_h3f"
    donor = "electronic_diode_schottky_sod_323_toshiba_cus520_h3f"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=donor, model="Diode_SMD.3dshapes/D_SOD-323.step", page=2,
                 bounds_mm=[2.5, 1.25, .9], marking=dict(policy="verified_literal", text="HQ"))
    target, recipe = step_recipe.build(draft, recipes)
    assert (target, recipe) == (key, recipes[key])
    assert recipe["model"] == recipes[donor]["model"]
    assert recipe["marking"]["text"] == "HQ"
    assert key in recipe["marking"]["evidence"]["file"]
    assert recipe["represented_mpn"] == "CUS08F30,H3F"
    for bad in [dict(page=1), dict(model="wrong.step"), dict(bounds_mm=[2.5, 1.25, 1.11]),
                dict(marking=dict(policy="verified_literal", text="RA"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)


def test_mm3z_draft_preserves_cathode_and_checks_marking(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_diode_zener_sod_323_onsemi_mm3z12vt1g"
    donor = "electronic_diode_zener_sod_323_onsemi_mm3z3v3t1g"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=donor, model="Diode_SMD.3dshapes/D_SOD-323.step", page=3,
                 bounds_mm=[2.5, 1.25, .9], marking=dict(policy="verified_literal", text="0N\n."))
    assert step_recipe.build(draft, recipes) == (key, recipes[key])
    assert recipes[donor]["marking"]["text_regions_mm"][0][0] == "05"
    for change in [dict(page=1), dict(bounds_mm=[2.5, 1.25, 1.11]), dict(template=key),
                   dict(model="D_SOD-123.step"), dict(marking=dict(draft["marking"], text="ON\n."))]:
        with pytest.raises(ValueError, match="MM3Z"):
            step_recipe.build({**draft, **change}, recipes)


def test_radial_draft_only_stretches_straight_sleeve(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_5_mm_diameter_11_mm_tall_electrolytic_100_micro_farad_16_volt_panasonic_eca_1cm101i"
    template = "electronic_capacitor_5_mm_diameter_5_mm_tall_electrolytic_10_micro_farad_25_volt_panasonic_ece_a1eks100i"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[5., 5., 13.], page=2,
                 marking=dict(policy="illustrative_literal", text="100uF\n16V",
                              maximum_width_mm=3.4, maximum_height_mm=3.4),
                 camera_direction=[.32, -3., .5])
    target, recipe = step_recipe.build(draft, recipes)
    assert (target, recipe) == (key, recipes[key])
    assert recipe["model"]["radial_stretch"]["extra_height"] == 6.
    assert recipes[template]["model"]["radial_stretch"]["extra_height"] == 0.
    assert "display_scale_xyz" not in recipe["model"]
    assert recipe["camera_direction"] == [.32, -3., .5]
    for direction in ([0, 0, 1], [0, float("nan"), 1], None):
        with pytest.raises(ValueError, match="camera"):
            step_recipe.build(dict(draft, camera_direction=direction), {template: recipes[template]})
    with pytest.raises(ValueError, match="Existing recipe differs"):
        step_recipe.build(dict(draft, camera_direction=[1., -3., .5]), recipes)
    for bad in [dict(bounds_mm=[5, 5, 11]), dict(model="different.step"),
                dict(marking=dict(draft["marking"], policy="verified_literal"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)


def test_radial_6_3_uses_its_own_sleeve_and_lead_span(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_6_3_mm_diameter_11_2_mm_tall_electrolytic_100_micro_farad_16_volt_panasonic_eeufc1c101"
    template = "electronic_capacitor_6_3_mm_diameter_11_mm_tall_electrolytic_10_micro_farad_100_volt"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[6.3, 6.3, 13.2], page=5,
                 marking=dict(policy="illustrative_literal", text="100uF\n16V",
                              maximum_width_mm=4.0, maximum_height_mm=3.4),
                 camera_direction=[.32, -3., .5])
    target, recipe = step_recipe.build(draft, recipes)
    assert (target, recipe) == (key, recipes[key])
    assert recipe["package"] == "radial_6_3x11_2_pitch2_5"
    assert recipe["model"]["radial_stretch"]["extra_height"] == pytest.approx(4.9)
    assert recipes[template]["model"]["radial_stretch"]["extra_height"] == 4.7
    for bad in [dict(bounds_mm=[5., 5., 13.2]), dict(bounds_mm=[6.3, 6.3, 11.2]),
                dict(model=draft["model"].replace("D6.3", "D5.0"))]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)


def test_radial_10mm_requires_5mm_pitch_and_matching_sleeve(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_10_mm_diameter_20_mm_tall_electrolytic_1000_micro_farad_25_volt_panasonic_eeufr1e102"
    template = "electronic_capacitor_10_mm_diameter_20_mm_tall_electrolytic_2200_micro_farad_16_volt"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[10., 10., 22.], page=5,
                 marking=dict(policy="illustrative_literal", text="1000 µF\n25V",
                              maximum_width_mm=6.8, maximum_height_mm=4.5),
                 camera_direction=[.32, -3., .5])
    target, recipe = step_recipe.build(draft, recipes)
    assert (target, recipe) == (key, recipes[key])
    assert recipe["package"] == "radial_10x20_pitch5"
    assert recipe["model"]["radial_stretch"]["extra_height"] == 10.
    with pytest.raises(ValueError, match="footprint"):
        step_recipe.build({**draft, "model": draft["model"].replace("P5.00", "P2.50")}, recipes)
    recipes[template]["model"]["radial_stretch"]["center_xy"] = [1.25, 0.]
    with pytest.raises(ValueError, match="pitch"):
        step_recipe.build(draft, recipes)


def test_cfr25_axial_bands_match_value_order_and_tolerance(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_resistor_quarter_watt_through_hole_2000000_ohm_yageo_cfr_25jb_52_2m"
    part = yaml.safe_load((intake.ROOT / "config/zcode_part_details" / key / "working.yaml").read_bytes())
    recipe = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())[key]
    bands = step_recipe.cfr25_bands(part)
    assert bands == recipe["marking"]["bands"] == ["red", "black", "green", "gold"]
    assert " / ".join(bands) == recipe["marking"]["text"]
    assert recipe["marking"]["body_span_mm"] == [1.93, 8.23]
    for change in (dict(resistance_ohm=2000), dict(tolerance_percent=1), dict(rated_power_w=.5)):
        with pytest.raises(ValueError):
            step_recipe.cfr25_bands(dict(part, electrical={**part["electrical"], **change}))
    with pytest.raises(ValueError):
        step_recipe.cfr25_bands(dict(part, part_number_manufacturer="CFR-25JB-52-2M2"))


def test_fds6630a_checks_all_eight_pins_and_case(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_transistor_soic_8_mosfet_n_channel_enhancement_mode_30_volt_onsemi_fds6630a"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    template = "electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr"
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[6., 4.9, 1.75], page=2, marking=dict(policy="verified_literal",
                 text="FDS\n6630A", maximum_width_mm=2.90, maximum_height_mm=1.44,
                 rotation_degrees=270, offset_x_mm=-.43))
    assert step_recipe.build(draft, recipes)[1] == recipes[key]
    for change in (dict(page=1), dict(bounds_mm=[6., 4.9, 1.6]), dict(model="other.step")):
        with pytest.raises(ValueError, match="FDS6630A"):
            step_recipe.build({**draft, **change}, recipes)
    load_yaml = step_recipe.yaml.safe_load

    def swapped(blob):
        part = load_yaml(blob)
        part["pins"]["pin_4"]["name"] = "S"
        return part

    monkeypatch.setattr(step_recipe.yaml, "safe_load", swapped)
    with pytest.raises(ValueError, match="SSSGDDDD"):
        step_recipe.build(draft, recipes)


def test_sot23_mosfet_preserves_gsd_and_scales_only_height(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmp3098l_7"
    template = "electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_alpha_omega_semicon_ao3401a"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[2.5, 3., 1.025], page=1,
                 marking=dict(policy="verified_literal", text="DMB", maximum_width_mm=1.5,
                              maximum_height_mm=.48, rotation_degrees=270, offset_y_mm=.31))
    _, recipe = step_recipe.build(draft, recipes)
    assert recipe == recipes[key]
    assert recipe["package"] == "sot_23_3"
    assert recipe["model"]["display_scale_xyz"] == [1., 1., 1.025 / 1.2]
    for bad in [dict(bounds_mm=[2.4, 2.9, 1.025]), dict(model="different.step"),
                dict(template="electronic_ic_other")]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, recipes)
    load_yaml = step_recipe.yaml.safe_load

    def swapped(blob):
        part = load_yaml(blob)
        part["pins"]["pin_2"]["name"] = "D"
        return part

    monkeypatch.setattr(step_recipe.yaml, "safe_load", swapped)
    with pytest.raises(ValueError, match="GSD"):
        step_recipe.build(draft, recipes)


@pytest.mark.parametrize("rank,order,page", [("640", "BAT60A", 1), ("1026", "SN74AHC125DR", 18)])
def test_legacy_marking_requires_the_reviewed_pdf(monkeypatch, tmp_path, rank, order, page):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import check_scenes

    key = check_scenes.REUSED[rank]
    recipe = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())[key]
    source = intake.ROOT / "parts_source" / key / "datasheet.pdf"
    monkeypatch.setattr(check_scenes, "HERE", tmp_path)
    local = tmp_path / "evidence" / rank / "datasheet.pdf"
    local.parent.mkdir(parents=True)
    local.write_bytes(source.read_bytes())
    part = dict(product_url="https://example.org")
    assert check_scenes.marking_evidence(rank, recipe, part)["page"] == page
    with pytest.raises(ValueError, match=order):
        check_scenes.marking_evidence(rank, dict(recipe, marking=dict(recipe["marking"], text="wrong")), part)
    local.write_bytes(b"mismatch")
    with pytest.raises(ValueError, match=order):
        check_scenes.marking_evidence(rank, recipe, part)


def test_tantalum_requires_matching_case_and_target_marking(monkeypatch):
    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_3528_kemet_b_tantalum_47_micro_farad_10_volt_kemet_t491b476k010at"
    template = "electronic_capacitor_3528_kemet_b_tantalum_10_micro_farad_20_volt_kemet_t491b106k020at"
    recipes = json.loads((intake.ROOT / "source_file/display_render/recipes.json").read_bytes())
    draft = dict(id=key, template=template, model=recipes[template]["model"]["relative_path"],
                 bounds_mm=[3.5, 2.8, 1.9], page=17,
                 marking=dict(policy="verified_literal", text="476\n10", rotation_degrees=90,
                              maximum_width_mm=1.33, maximum_height_mm=1.04, offset_x_mm=.18))
    assert step_recipe.build(draft, recipes) == (key, recipes[key])
    assert recipes[template]["marking"]["text"] == "106\n20"
    for bad in [dict(bounds_mm=[2.8, 3.5, 1.9]), dict(model="different.step")]:
        with pytest.raises(ValueError, match="tantalum"):
            step_recipe.build({**draft, **bad}, recipes)
    recipes[template]["package"] = "tantalum_3216_kemet_a"
    with pytest.raises(ValueError, match="tantalum"):
        step_recipe.build(draft, recipes)


def test_polarized_can_uses_native_geometry_and_positive_pin_one(monkeypatch, tmp_path):
    from hashlib import sha256
    from helper.three_d.kicad_step import step
    import yaml

    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    key = "electronic_capacitor_5_mm_diameter_5_8_mm_tall_electrolytic_47_micro_farad_16_volt_panasonic_eeefk1c470ur"
    path = tmp_path / "can.step"
    raw = b"Copyright (C) 2018, kicad StepUp\nCC-BY-SA 4.0 with the following exception\nENDSEC;"
    path.write_bytes(raw)
    monkeypatch.setattr(step, "locate_model", lambda name: path)
    draft = dict(id=key, model="Capacitor_SMD.3dshapes/CP_Elec_5x5.8.step", bounds_mm=[6.5, 5.3, 5.8],
                 page=47, reviewed_step_sha256=sha256(raw).hexdigest(),
                 marking=dict(policy="verified_literal", text="47\nC FK.", maximum_width_mm=1.92,
                              maximum_height_mm=1.48, rotation_degrees=180, offset_x_mm=-.55))
    _, recipe = step_recipe.build(draft, {})
    assert recipe["family"] == "aluminum_capacitor"
    assert recipe["model"]["metal_top_marking"]
    assert recipe["model"]["required_roles"] == ["termination", "ceramic", "coating"]
    for bad in [dict(bounds_mm=[6.6, 5.3, 5.8]), dict(bounds_mm=[6.5, 5.3, 5.4]),
                dict(native_height_mm=5.4), dict(model="Capacitor_SMD.3dshapes/CP_Elec_5x5.4.step")]:
        with pytest.raises(ValueError):
            step_recipe.build({**draft, **bad}, {})
    source = intake.ROOT / step_recipe.catalogue_record("", key)
    part = yaml.safe_load(source.read_bytes())
    part["pins"]["pin_1"]["name"] = "-"
    part["pins"]["pin_2"]["name"] = "+"
    copy = tmp_path / "working.yaml"
    copy.write_text(yaml.safe_dump(part), encoding="utf8")
    monkeypatch.setattr(step_recipe, "catalogue_record", lambda *_: copy)
    with pytest.raises(ValueError, match="pin order"):
        step_recipe.build(draft, {})


def test_new_step_needs_exact_footprint_bytes_and_license(monkeypatch, tmp_path):
    from hashlib import sha256
    from helper.three_d.kicad_step import step

    monkeypatch.syspath_prepend(str(intake.ROOT / "queue/301_600"))
    import step_recipe

    path = tmp_path / "test.step"
    raw = b"Copyright (C) 2024, KiCAD\nCC-BY-SA 4.0 with the following exception\nENDSEC;"
    path.write_bytes(raw)
    monkeypatch.setattr(step, "locate_model", lambda name: path)
    draft = dict(model="Package_SO.3dshapes/Test.step", bounds_mm=[4, 3, 1],
                 reviewed_step_sha256=sha256(raw).hexdigest())
    model = step_recipe.reviewed_model(draft, "Package_SO:Test")
    assert model["copyright"] == "2024 KiCAD"
    assert model["required_roles"] == ["coating", "termination", "pin_indicator"]
    scaled = step_recipe.reviewed_model({**draft, "native_height_mm": 1.25}, "Package_SO:Test")
    assert scaled["expected_bounds_mm"] == [4, 3, 1.25]
    assert draft["bounds_mm"] == [4, 3, 1]
    for height in (True, 0, -1, float("nan"), float("inf"), "1"):
        with pytest.raises(ValueError, match="height"):
            step_recipe.reviewed_model({**draft, "native_height_mm": height}, "Package_SO:Test")
    with pytest.raises(ValueError, match="footprint"):
        step_recipe.reviewed_model(draft, "Package_SO:Other")
    path.write_bytes(b"unreviewed")
    with pytest.raises(ValueError, match="changed"):
        step_recipe.reviewed_model(draft, "Package_SO:Test")
    draft["reviewed_step_sha256"] = sha256(path.read_bytes()).hexdigest()
    with pytest.raises(ValueError, match="license"):
        step_recipe.reviewed_model(draft, "Package_SO:Test")
    header = (b"Copyright (C) 2018, kicad StepUp\nGNU General Public License\n"
              b"either version 3 or any later version\n")
    exception = b"As a special exception, if you create a design"
    for raw in (header + b"ENDSEC;", header + b"ENDSEC;" + exception):
        path.write_bytes(raw)
        draft["reviewed_step_sha256"] = sha256(raw).hexdigest()
        with pytest.raises(ValueError, match="license"):
            step_recipe.reviewed_model(draft, "Package_SO:Test")
    path.write_bytes(header + exception + b"\nENDSEC;")
    draft["reviewed_step_sha256"] = sha256(path.read_bytes()).hexdigest()
    assert step_recipe.reviewed_model(draft, "Package_SO:Test")["license"].startswith("GPL-3.0")
