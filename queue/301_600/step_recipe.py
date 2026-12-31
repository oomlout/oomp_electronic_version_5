"""Reuse reviewed KiCad IC, polarized capacitor or tactile switch geometry. The new part supplies its own size, marking and evidence."""
from hashlib import sha256
import math
import re

import yaml

from check_scenes import ROOT, catalogue_record


def reviewed_model(draft, footprint):
    """Check first-use STEP models against the footprint, file hash and reviewed material mapping."""
    from helper.three_d.kicad_step.step import locate_model

    match = re.fullmatch(r"(Package_[A-Za-z0-9_]+):([A-Za-z0-9_.+-]+)", footprint)
    can = re.fullmatch(r"(Capacitor_SMD):(CP_Elec_[0-9.]+x[0-9.]+)", footprint)
    axial = re.fullmatch(r"(Resistor_THT):(R_Axial_DIN0207_L6\.3mm_D2\.5mm_P10\.16mm_Horizontal)", footprint)
    b3s = re.fullmatch(r"(Button_Switch_SMD):(SW_SPST_B3S-1000)", footprint)
    relay = re.fullmatch(r"(Relay_SMD):(Relay_DPDT_Kemet_EE2_NUH_DoubleCoil)", footprint)
    match = match or can or axial or b3s or relay
    if not match or draft["model"] != f"{match[1]}.3dshapes/{match[2]}.step":
        raise ValueError("Review the footprint and its matching KiCad STEP")
    path = draft["model"]
    raw = locate_model(path).read_bytes()
    digest = sha256(raw).hexdigest()
    if digest != draft["reviewed_step_sha256"]:
        raise ValueError("Review changed KiCad STEP before use")
    header = raw.partition(b"ENDSEC;")[0].decode("utf-8", errors="replace")
    owner = re.search(r"Copyright \(C\) (\d{4}), (KiCAD|kicad StepUp)\b", header)
    if (owner and "CC-BY-SA 4.0" in header
            and "with the following exception" in header):
        license_name = "CC-BY-SA-4.0 with KiCad library exception; see original STEP header"
        license_url = "https://www.kicad.org/libraries/license/"
    elif (owner and owner[2] == "kicad StepUp" and "GNU General Public License" in header
          and "either version 3" in header and "any later version" in header
          and "As a special exception, if you create a design" in header):
        license_name = "GPL-3.0-or-later with design exception; see original STEP header"
        license_url = "https://www.gnu.org/licenses/gpl-3.0.html"
    else:
        raise ValueError("Review the STEP copyright and license")
    bounds = list(draft["bounds_mm"])
    if "native_height_mm" in draft:
        height = draft["native_height_mm"]
        if type(height) not in (int, float) or not math.isfinite(height) or height <= 0:
            raise ValueError("Provide a positive measured STEP height")
        bounds[2] = height
    roles = {"0.148,0.145,0.145": "coating", "0.824,0.820,0.781": "termination",
             "0.691,0.664,0.598": "pin_indicator"}
    if relay:
        roles = {"0.895,0.891,0.813": "coating", "0.824,0.820,0.781": "termination",
                 "0.250,0.262,0.281": "pin_indicator"}
    if can:
        roles = {"0.824,0.820,0.781": "termination", "0.148,0.145,0.145": "ceramic"}
    if axial:
        roles = {"0.883,0.711,0.492": "coating", "0.824,0.820,0.781": "termination"}
    if b3s:
        # The cream plunger uses the studio's warm off-white rough plastic.
        roles = {"0.148,0.145,0.145": "coating", "0.508,0.508,0.508": "termination",
                 "0.824,0.820,0.781": "termination", "0.895,0.891,0.813": "ceramic"}
    model = dict(relative_path=path, sha256=digest, expected_bounds_mm=bounds,
                dimension_tolerance_mm=0.015, role_by_source_colour=roles,
                required_roles=list(dict.fromkeys(roles.values())), copyright=f"{owner[1]} {owner[2]}",
                license=license_name, license_url=license_url,
                source_url="https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/" + path)
    if can:
        model["metal_top_marking"] = True
        model["required_roles"].append("coating")
    return model


def cfr25_bands(part):
    """Yageo CFR-25JB-52, V.3 pp. 2–3, 14. Whole ohms from 10 to 10M."""
    value = part["electrical"]["resistance_ohm"]
    if type(value) is not int or not 10 <= value <= 10_000_000:
        raise ValueError("Check CFR-25 resistance")
    exponent = len(str(value)) - 2
    digits, rest = divmod(value, 10**exponent)
    unit, suffix = ((1_000_000, "M") if value >= 1_000_000 else
                    (1000, "K") if value >= 1000 else (1, "R"))
    order = f"CFR-25JB-52-{value // unit}{suffix}"
    if (rest or value % unit or part["manufacturer"] != "YAGEO"
            or part["part_number_manufacturer"] != order
            or part["taxonomy_4"] != f"{value}_ohm"
            or part["electrical"]["tolerance_percent"] != 5
            or part["electrical"]["rated_power_w"] != .25):
        raise ValueError("Check CFR-25 order, power, resistance and tolerance")
    colours = "black brown red orange yellow green blue violet grey white".split()
    return [colours[digits // 10], colours[digits % 10], colours[exponent], "gold"]


def cus08f30_recipe(draft, recipes):
    """Reuse the USC body and cathode stripe with the CUS08F30 print and lands."""
    key = draft["id"]
    template = "electronic_diode_schottky_sod_323_toshiba_cus520_h3f"
    donor = recipes[template]
    record = catalogue_record("", key)
    part = yaml.safe_load((ROOT / record).read_bytes())
    source = yaml.safe_load((ROOT / catalogue_record("", template)).read_bytes())
    pdf = record.with_name("datsheet.pdf")
    digest = sha256((ROOT / pdf).read_bytes()).hexdigest()
    if (part["manufacturer"] != "Toshiba" or part["part_number_manufacturer"] != "CUS08F30,H3F"
            or draft.get("template") != template or draft["page"] != 2
            or digest != "7479e29438d026bd97f3174ead1538c7bfc356efd336db44f790ff141b780889"
            or draft["marking"] != {"policy": "verified_literal", "text": "HQ"}):
        raise ValueError("Check CUS08F30 order, drawing revision and fixed HQ code")
    footprint = yaml.safe_load((ROOT / "config/kicad_custom" / (key + ".yaml")).read_bytes())["footprint"]
    if (draft["model"] != donor["model"]["relative_path"] or draft["bounds_mm"] != [2.5, 1.25, .9]
            or part["dimensions_mm"] != source["dimensions_mm"] or part["pins"] != source["pins"]
            or part["kicad"]["symbol"] != "Device:D_Schottky"
            or part["kicad"]["machine_solder"] != "OOMP_Custom:" + key or footprint["view"] != "top"
            or footprint["pads"] != [[1, -1.15, 0, .8, .9], [2, 1.15, 0, .8, .9]]):
        raise ValueError("Check CUS08F30 pin 1 cathode, envelope and Fig. 8.1 lands")
    handoff = part["drawing_handoff"]
    evidence = dict(file=pdf.as_posix(), source_record=record.as_posix(), sha256=digest,
                    document=part["datasheet_note"], page=2, rule=handoff["marking"])
    marking = dict(donor["marking"], text="HQ", evidence=evidence, appearance_status=handoff["marking"])
    result = dict(donor, represented_mpn=part["part_number_manufacturer"], marking=marking,
                  appearance_status=handoff["model_reference"])
    if key in recipes and recipes[key] != result:
        raise ValueError(f"Existing recipe differs for {key}. Review it separately.")
    return key, result


def mm3z_recipe(draft, recipes):
    """Use case 477 style 1 only, including the lower Pb-free dot in the same print revision."""
    key = draft["id"]
    record = catalogue_record("", key)
    part = yaml.safe_load((ROOT / record).read_bytes())
    template = "electronic_diode_zener_sod_323_onsemi_mm3z3v3t1g"
    donor = recipes[template]
    pdf = record.with_name("datsheet.pdf")
    digest = sha256((ROOT / pdf).read_bytes()).hexdigest()
    order = part["part_number_manufacturer"]
    # Reviewed rows in MM3Z2V4T1/D Rev. 15, p. 3. Never infer the code from voltage.
    code = {"MM3Z12VT1G": "0N", "MM3Z5V6T1G": "0C"}.get(order)
    if (not code or part["manufacturer"] != "onsemi"
            or key != "electronic_diode_zener_sod_323_onsemi_" + order.lower()
            or draft.get("template") != template or draft["page"] != 3
            or digest != donor["marking"]["evidence"]["sha256"]
            or draft["marking"] != {"policy": "verified_literal", "text": code + "\n."}):
        raise ValueError("Check MM3Z order, print revision, marking row and Pb-free dot")
    source = yaml.safe_load((ROOT / catalogue_record("", template)).read_bytes())
    custom = ROOT / "config/kicad_custom"
    def lands(name):
        return yaml.safe_load((custom / (name + ".yaml")).read_bytes())["footprint"]
    if (draft["model"] != donor["model"]["relative_path"]
            or draft["bounds_mm"] != [2.5, 1.25, .9] or part["dimensions_mm"] != source["dimensions_mm"]
            or part["kicad"]["symbol"] != "Device:D_Zener" or part["pins"] != source["pins"]
            or part["kicad"]["machine_solder"] != "OOMP_Custom:" + key or lands(key) != lands(template)):
        raise ValueError("Check MM3Z cathode, dimensions and recommended lands")
    handoff = part["drawing_handoff"]
    evidence = dict(file=pdf.as_posix(), source_record=record.as_posix(), sha256=digest,
                    document=part["datasheet_note"], page=3, rule=handoff["marking"])
    regions = donor["marking"]["text_regions_mm"]
    if [r[0] for r in regions] != ["05", "."]:
        raise ValueError("Recheck the case 477 marking regions")
    marking = dict(donor["marking"], evidence=evidence, appearance_status=handoff["marking"],
                   text=draft["marking"]["text"], text_regions_mm=[[code, *regions[0][1:]], list(regions[1])])
    result = dict(donor, represented_mpn=order, marking=marking, appearance_status=handoff["model_reference"])
    if key in recipes and recipes[key] != result:
        raise ValueError(f"Existing recipe differs for {key}. Review it separately.")
    return key, result


def ee2_latching_recipe(draft, recipes):
    """The ten-terminal NUH body has separate set and reset coils."""
    key = draft["id"]
    record = catalogue_record("", key)
    part = yaml.safe_load((ROOT / record).read_bytes())
    notes = part["drawing_handoff"]
    pdf = record.with_name("datsheet.pdf")
    digest = sha256((ROOT / pdf).read_bytes()).hexdigest()
    expected = dict(zip("1 3 4 5 6 7 8 9 10 12".split(),
                        "SET+ NC2 COM2 NO2 RESET+ RESET- NO1 COM1 NC1 SET-".split()))
    pins = list(part["pins"].values())
    footprint = part["kicad"]["machine_solder"]
    if (part["part_number_manufacturer"] != "EE2-3TNUH-L" or part["manufacturer"] != "KEMET"
            or part["kicad"]["symbol"] != "Relay:EE2-3TNUH"
            or footprint != "Relay_SMD:Relay_DPDT_Kemet_EE2_NUH_DoubleCoil"
            or len(pins) != 10 or any(p["type"] != "passive" for p in pins)
            or {p["number"]: p["name"] for p in pins} != expected
            or draft.get("reviewed_step_sha256") != "e538d1b2ba393cd765361203d3e9465be75befe583a3648b75f6b7bb1933eb47"
            or digest != "ac3c165c04b3334bd66a1f3084609f31276546dc2917095b384bd2511eecd90b"
            or draft["bounds_mm"] != [7.5, 15, 10] or "native_height_mm" in draft
            or [part["dimensions_mm"][k] for k in ("length", "width", "height")] != draft["bounds_mm"]
            or draft["page"] != 11
            or draft["marking"] != {"policy": "illustrative_literal", "text": "EE2-3TNUH"}):
        raise ValueError("Review the EE2 dual-coil order, pin map, drawing and legend")
    evidence = dict(file=pdf.as_posix(), source_record=record.as_posix(), sha256=digest,
                    document=part["datasheet_note"], page=11, rule=notes["marking"])
    marking = dict(draft["marking"], font_file="arialbd.ttf", evidence=evidence,
                   appearance_status=notes["marking"], maximum_width_mm=8.2, maximum_height_mm=1.35,
                   rotation_degrees=90, physical_aspect=True)
    result = dict(schema_version=1, family="relay", package="ee2_nuh_double_coil",
                  model=reviewed_model(draft, footprint), represented_manufacturer=part["manufacturer"],
                  represented_mpn=part["part_number_manufacturer"], marking=marking,
                  appearance_status=notes["model_reference"],
                  output=dict(pixels=1400, samples=256, thumbnail_pixels=512))
    if key in recipes and recipes[key] != result:
        raise ValueError(f"Existing recipe differs for {key}. Review it separately.")
    return key, result


def check_sot23_bounds(dims, native_xy, bounds):
    """Keep STEP X/Y unscaled. Require drawing maxima unless minima establish a range."""
    x, y, z = bounds
    xmax, ymax = dims["overall_width_across_leads_max"], dims["body_length_max"]
    xmin = dims.get("overall_width_across_leads_min", xmax)
    ymin = dims.get("body_length_min", ymax)
    zmin, zmax = dims.get("minimum_height", z), dims["maximum_height"]
    if (not all(type(t) in (float, int) and math.isfinite(t) and t > 0
                for t in (xmin, xmax, ymin, ymax, zmin, zmax))
            or native_xy != (x, y) or z != dims["height"]
            or not (xmin <= x <= xmax and ymin <= y <= ymax and zmin <= z <= zmax)):
        raise ValueError("Check SOT-23 span, length and drawing height against limits")


def build(draft, recipes):
    base = {"id", "model", "bounds_mm", "page", "marking"}
    if "camera_direction" in draft and draft.get("id", "").startswith("electronic_capacitor_"):
        base.add("camera_direction")
    if set(draft) not in (base | {"template"}, base | {"reviewed_step_sha256"},
                          base | {"reviewed_step_sha256", "native_height_mm"}):
        raise ValueError("Supply id, model, bounds_mm, page, marking and either template or reviewed_step_sha256")
    key = draft["id"]
    if key == "electronic_relay_signal_dpdt_double_coil_latching_3_volt_surface_mount_kemet_ee2_3tnuh_l":
        return ee2_latching_recipe(draft, recipes)
    if key == "electronic_diode_schottky_sod_323_toshiba_cus08f30_h3f":
        return cus08f30_recipe(draft, recipes)
    if key.startswith("electronic_diode_zener_sod_323_onsemi_mm3z"):
        return mm3z_recipe(draft, recipes)
    axial = key.startswith("electronic_resistor_quarter_watt_through_hole_")
    switch = key.startswith("electronic_switch_tactile_")
    capacitor = key.startswith("electronic_capacitor_")
    mosfet = key.startswith("electronic_transistor_sot_23_mosfet_")
    fds6630a = key == "electronic_transistor_soic_8_mosfet_n_channel_enhancement_mode_30_volt_onsemi_fds6630a"
    if (key == draft.get("template") or
            not (fds6630a or re.fullmatch(r"electronic_(ic|switch_tactile|capacitor|transistor_sot_23_mosfet|resistor_quarter_watt_through_hole)_[a-z0-9_]+", key))):
        raise ValueError("Choose a distinct IC, axial resistor, SOT-23 MOSFET, FDS6630A, capacitor or tactile switch target and template")
    record = catalogue_record("", key)
    part = yaml.safe_load((ROOT / record).read_bytes())
    footprint = part["kicad"]["machine_solder"]
    category = "resistor" if axial else "switch" if switch else "capacitor" if capacitor else "transistor" if mosfet or fds6630a else "ic"
    if part["taxonomy_2"] != category or not footprint:
        raise ValueError("Check the target category and footprint")
    tantalum = capacitor and part.get("taxonomy_4") == "tantalum"
    radial = capacitor and footprint.startswith("Capacitor_THT:")
    if "camera_direction" in draft:
        if not radial or "template" not in draft or draft["camera_direction"] is None:
            raise ValueError("Only radial sleeve drafts can specify a camera direction")
        from kicad_agents.display_render_studio import studio_for_recipe
        camera = studio_for_recipe({}, draft)
        if camera is None:
            raise ValueError("Invalid radial camera direction")
    chip = capacitor and part.get("taxonomy_3") == "0402"
    can = capacitor and not (tantalum or radial or chip)
    family = ("axial_resistor" if axial else "radial_aluminum_capacitor" if radial else "tantalum_capacitor" if tantalum else "aluminum_capacitor" if can
              else "chip_capacitor" if chip else "switch" if switch else "integrated_circuit")
    if axial and (set(draft) != base | {"reviewed_step_sha256"} or draft["page"] != 14
                  or footprint != "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal"
                  or part["kicad"]["symbol"] != "Device:R_Small"
                  or [part["pins"][f"pin_{i}"]["type"] for i in (1, 2)] != ["passive", "passive"]):
        raise ValueError("Check CFR-25 footprint, symbol, marking page and unscaled STEP")
    if capacitor and not chip and (part["kicad"]["symbol"] != "Device:C_Polarized"
                      or [part["pins"][f"pin_{i}"]["name"] for i in (1, 2)] != ["+", "-"]):
        raise ValueError("Check polarized capacitor symbol and pin order")
    if fds6630a:
        # The SOIC STEP supplies the body only. Verify all eight electrical terminals separately.
        if (part["part_number_manufacturer"] != "FDS6630A"
                or part["kicad"]["symbol"] != "Transistor_FET:FDS6630A"
                or footprint != "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm"
                or draft["model"] != "Package_SO.3dshapes/SOIC-8_3.9x4.9mm_P1.27mm.step"
                or "template" not in draft or draft["bounds_mm"] != [6., 4.9, 1.75]
                or draft["page"] != 2 or draft["marking"].get("text") != "FDS\n6630A"
                or len(part["pins"]) != 8
                or any((p.get("number"), p.get("name"), p.get("type")) !=
                       (str(i), name, "input" if name == "G" else "passive")
                       for i, name in enumerate("SSSGDDDD", 1)
                       for p in [part["pins"].get(f"pin_{i}", {})])):
            raise ValueError("Check FDS6630A case 751EB, SSSGDDDD pin order and stamp")
    if mosfet:
        symbol = {"p_channel": "Q_PMOS_GSD", "n_channel": "Q_NMOS_GSD"}.get(part["taxonomy_5"])
        if (not symbol or part["taxonomy_3"] != "sot_23" or part["taxonomy_4"] != "mosfet"
                or part["taxonomy_6"] != "enhancement_mode"
                or part["kicad"]["symbol"] != "Transistor_FET:" + symbol
                or footprint != "Package_TO_SOT_SMD:SOT-23"
                or draft["model"] != "Package_TO_SOT_SMD.3dshapes/SOT-23.step"
                or not draft.get("template", "").startswith("electronic_transistor_sot_23_mosfet_")
                or len(part["pins"]) != 3
                or any((str(part["pins"][f"pin_{i}"]["number"]), part["pins"][f"pin_{i}"]["name"]) != (str(i), name)
                       for i, name in enumerate("GSD", 1))):
            raise ValueError("Check SOT-23 MOSFET template, channel, symbol and GSD pin order")
    if chip:
        if (footprint != "Capacitor_SMD:C_0402_1005Metric"
                or part["kicad"]["symbol"] != "Device:C"
                or part["electrical"].get("polarized") is not False
                or set(part["pins"]) != {"pin_1", "pin_2"}
                or any((part["pins"][f"pin_{i}"]["number"], part["pins"][f"pin_{i}"]["type"])
                       != (str(i), "passive") for i in (1, 2))
                or draft.get("template") != "electronic_capacitor_0402_100_pico_farad"
                or draft["model"] != "Capacitor_SMD.3dshapes/C_0402_1005Metric.step"
                or draft["marking"] != {"policy": "unmarked_illustration", "text": ""}):
            raise ValueError("Check nonpolar 0402 MLCC, passive terminals, footprint and blank illustration")
    elif tantalum:
        match = re.fullmatch(r"Capacitor_Tantalum_SMD:(CP_EIA-[A-Za-z0-9_-]+)", footprint)
        if (not match or "template" not in draft
                or draft["model"] != f"Capacitor_Tantalum_SMD.3dshapes/{match[1]}.step"
                or recipes[draft["template"]]["package"] != "tantalum_" + part["taxonomy_3"]):
            raise ValueError("Check tantalum package, footprint and reviewed template")
    elif radial:
        # These reviewed models have a body as tall as its diameter plus 2 mm lead stubs.
        diameter = part["dimensions_mm"]["diameter"]
        pitch = part["dimensions_mm"]["lead_pitch"]
        if (diameter, pitch) not in {(5., 2.5), (6.3, 2.5), (8., 3.5), (10., 5.)}:
            raise ValueError("Review the radial diameter and lead pitch")
        radial_name = f"CP_Radial_D{diameter:.1f}mm_P{pitch:.2f}mm"
        if ("template" not in draft
                or footprint != "Capacitor_THT:" + radial_name
                or draft["model"] != f"Capacitor_THT.3dshapes/{radial_name}.step"
                or part.get("taxonomy_5") != "electrolytic"):
            raise ValueError("Review the radial footprint, pitch and sleeve template")
    elif can:
        size = re.fullmatch(r"Capacitor_SMD:CP_Elec_(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", footprint)
        if (not size or part.get("taxonomy_5") != "electrolytic"
                or "reviewed_step_sha256" not in draft or "native_height_mm" in draft
                or tuple(map(float, size.groups())) != (part["dimensions_mm"]["diameter"], part["dimensions_mm"]["height"])):
            raise ValueError("Check polarized can size, symbol, pin order and exact STEP")
    elif footprint.startswith(("Capacitor_SMD:", "Capacitor_Tantalum_SMD:")):
        raise ValueError("Select the capacitor target for this footprint")
    if switch:
        match = re.fullmatch(r"(Button_Switch_(?:SMD|THT)):([A-Za-z0-9_.+-]+)", footprint)
        if "template" not in draft and (
                key != "electronic_switch_tactile_surface_mount_omron_b3s_1000"
                or part["part_number_manufacturer"] != "B3S-1000"
                or footprint != "Button_Switch_SMD:SW_SPST_B3S-1000"
                or part["kicad"]["symbol"] != "Switch:SW_Push"
                or set(part["pins"]) != {"pin_1", "pin_2"}
                or any(p["type"] != "passive" for p in part["pins"].values())
                or draft["reviewed_step_sha256"] != "0316d6e13bff90dd0e5e6f86dc10440c73ba52f7693f75e74be603ab11036f2b"
                or draft["page"] != 2 or draft["bounds_mm"] != [9., 6.6, 4.3]
                or "native_height_mm" in draft):
            raise ValueError("Check B3S-1000 order, switch contacts and native STEP")
        if (not match or part["taxonomy_3"] != "tactile"
                or draft["model"] != f"{match[1]}.3dshapes/{match[2]}.step"
                or draft["marking"] != {"policy": "unmarked_illustration", "text": ""}):
            raise ValueError("Tactile switch needs the matching reviewed KiCad model and a blank illustration")
    if "template" in draft:
        donor = recipes[draft["template"]]
    else:
        donor = dict(schema_version=1, family=family, package="",
                     output=dict(pixels=1400, samples=256, thumbnail_pixels=512),
                     model=reviewed_model(draft, part["kicad"]["machine_solder"]))
    model = dict(donor["model"])
    allowed = {"relative_path", "source_url", "copyright", "license", "license_url", "expected_bounds_mm",
               "dimension_tolerance_mm", "role_by_source_colour", "sha256", "required_roles", "display_scale_xyz"}
    if radial:
        allowed.add("radial_stretch")
    if can:
        allowed.add("metal_top_marking")
    if (donor["family"] != family or set(model) - allowed
            or model["relative_path"] != draft["model"] or not draft["model"].endswith(".step")
            or ("disable_bump_for" in donor and not switch)):
        raise ValueError("Use a reviewed STEP recipe matching the target family and model path")
    notes = part["drawing_handoff"]
    dims = part["dimensions_mm"]
    x, y, z = draft["bounds_mm"]
    if not all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in (x, y, z)):
        raise ValueError("Provide positive, finite dimensions")
    sx, sy, sz = model["expected_bounds_mm"]
    if axial:
        if ((x, y, z) != (10.76, 2.5, 5.5) or dims["lead_pitch"] != 10.16
                or (dims["length"], dims["diameter"], dims["lead_diameter"]) != (6.3, 2.4, .55)):
            raise ValueError("Check CFR-25 nominal size, pitch and formed lead span")
    elif switch:
        # Switch dimensions use terminal span on X and the body width on Y.
        if ("display_scale_xyz" in model or abs(sz - z) > .001
                or abs(x - dims["overall_length"]) > .001 or abs(y - dims["width"]) > .001
                or abs(z - dims["height"]) > .001):
            raise ValueError("Check unscaled switch span, width and height")
    elif radial:
        if ((sx, sy, sz) != (diameter, diameter, diameter + 2.) or "display_scale_xyz" in model
                or (x, y, z) != (diameter, diameter, dims["height"] + 2.) or z < sz
                or model["radial_stretch"]["center_xy"] != [pitch / 2, 0.]
                or model["radial_stretch"]["radius"] != diameter / 2):
            raise ValueError("Check radial height including clipped leads, diameter and pitch")
        model["radial_stretch"] = dict(model["radial_stretch"], extra_height=z - sz)
    elif can:
        if (x > dims["terminal_span_max"] + .001 or x < dims["base_length"] - .001
                or abs(y - dims["base_width"]) > .001 or abs(z - dims["height"]) > .001):
            raise ValueError("Check polarized can span, base and height")
    elif chip:
        if ((sx, sy, sz) != (1., .5, .5) or "display_scale_xyz" in model
                or (x, y, z) != (sx, sy, sz)
                or (dims["length"], dims["width"], dims["height"]) != (x, y, z)):
            raise ValueError("Check nominal 0402 MLCC length, width and thickness against unscaled STEP")
    elif tantalum:
        if (abs(sx - x) > .001 or abs(sy - y) > .001 or z > sz + .001
                or any(abs(dims[k] - v) > .001 for k, v in zip(("length", "width", "height"), (x, y, z)))):
            raise ValueError("Check tantalum length, width and height")
    elif mosfet:
        check_sot23_bounds(dims, (sx, sy), (x, y, z))
    elif (abs(sx - x) > .001 or abs(sy - y) > .001 or z > dims.get("maximum_height", z) + .001
            or abs(z - dims.get("height", z)) > .001
            or abs(x - dims.get("overall_width_across_leads", x)) > .001
            or ("reviewed_step_sha256" in draft and "overall_width_across_leads" not in dims
                and abs(x - dims["width"]) > .001)
            or abs(y - dims.get("length", y)) > .001):
        raise ValueError("Check lead span, length and height against the selected STEP and drawing")
    if switch and (abs(sx - x) > .001 or abs(sy - y) > .001):
        raise ValueError("Check switch dimensions against the template")
    model.pop("display_scale_xyz", None)
    if not radial and abs(z - sz) > .001:
        if "height" not in dims:
            raise ValueError("A height adjustment needs an explicit drawing height")
        model["display_scale_xyz"] = [1., 1., z / sz]

    fields = draft["marking"]
    required = {"policy", "text"}
    if axial:
        bands = cfr25_bands(part)
        if fields != {"policy": "verified_literal", "text": " / ".join(bands)}:
            raise ValueError("Check CFR-25 band order")
    elif radial:
        required.update(("maximum_width_mm", "maximum_height_mm"))
        if (fields.get("policy") != "illustrative_literal" or set(fields) != required
                or not isinstance(fields["text"], str) or not fields["text"].strip()
                or any(type(fields[k]) not in (int, float) or not math.isfinite(fields[k]) or fields[k] <= 0
                       for k in ("maximum_width_mm", "maximum_height_mm"))):
            raise ValueError("Provide nominal sleeve lettering and its curved area")
    elif fields.get("policy") == "verified_literal":
        required.update(("rotation_degrees", "maximum_width_mm", "maximum_height_mm"))
        if (not isinstance(fields.get("text"), str) or not fields["text"].strip()
                or type(fields.get("rotation_degrees")) is not int
                or fields.get("rotation_degrees") not in (0, 90, 180, 270)):
            raise ValueError("Supply the verified fixed text and its orientation")
        for k in ("maximum_width_mm", "maximum_height_mm", "offset_x_mm", "offset_y_mm"):
            value = fields.get(k, 0)
            if (type(value) not in (float, int) or not math.isfinite(value)
                    or (k.startswith("maximum_") and value <= 0)):
                raise ValueError(f"Check {k}")
    elif fields.get("policy") != "unmarked_illustration" or fields != {"policy": "unmarked_illustration", "text": ""}:
        raise ValueError("Use a verified literal or an explicitly blank illustration")
    if not required <= fields.keys() or fields.keys() - required - {"offset_x_mm", "offset_y_mm"}:
        raise ValueError("Missing or unsupported marking fields")
    pdf = record.with_name("datsheet.pdf")
    evidence = dict(file=pdf.as_posix(), source_record=record.as_posix(),
                    sha256=sha256((ROOT / pdf).read_bytes()).hexdigest(),
                    document=part["datasheet_note"], page=draft["page"], rule=notes["marking"])
    marking = dict(fields, font_file="arialbd.ttf", evidence=evidence, appearance_status=notes["marking"])
    if axial:
        marking.update(bands=bands, body_span_mm=[1.93, 8.23])
    elif fields["text"] and not radial:
        marking["physical_aspect"] = True
    result = {k: donor[k] for k in ("schema_version", "family", "package", "output")}
    # Some older donors retained another part's package label. Keep a precise
    # STEP name when it matches, otherwise take the target's final IC level.
    stem = draft["model"].rsplit("/", 1)[-1][:-5].lower().replace("-", "_")
    if axial:
        result["package"] = "din0207_horizontal_10_16mm"
    elif switch:
        result["package"] = match[2]
        if "disable_bump_for" in donor:
            result["disable_bump_for"] = list(donor["disable_bump_for"])
    elif radial:
        result["package"] = f"radial_{diameter:g}x{dims['height']:g}_pitch{pitch:g}".replace(".", "_")
        if "camera_direction" in draft:
            result["camera_direction"] = camera["camera_direction"]
    elif can:
        result["package"] = footprint.split(":")[1]
        result["disable_bump_for"] = ["coating"]
    elif fds6630a:
        result["package"] = stem
    elif mosfet:
        result["package"] = "sot_23_3"
    elif not (tantalum or chip) and result["package"] != stem:
        result["package"] = next(part[f"taxonomy_{level}"] for level in range(13, 2, -1)
                                 if part.get(f"taxonomy_{level}"))
    result.update(model=model, represented_manufacturer=part["manufacturer"],
                  represented_mpn=part["part_number_manufacturer"], marking=marking,
                  appearance_status=notes["model_reference"])
    if key in recipes and recipes[key] != result:
        raise ValueError(f"Existing recipe differs for {key}. Review it separately.")
    return key, result
