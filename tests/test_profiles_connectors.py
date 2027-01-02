"""Connector evidence guards. Resolve ten real records without writing assets."""
import unittest
from pathlib import Path

import yaml

from helper.dimension.profiles import match as resolve


ROOT = Path(__file__).resolve().parents[1] / "parts_source"
PARTS = (
    "electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_10_pin_samtec_ftsh_105_01_l_d",
    "electronic_connector_header_long_2_54_mm_pitch_through_hole_6_pin",
    "electronic_connector_jst_ph_2_mm_pitch_through_hole_vertical_4_pin_jst_b4b_ph_k_s",
    "electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_8_pin_jst_s8b_ph_k_s",
    "electronic_connector_terminal_block_3_5_mm_pitch_through_hole_16_pin_green_4ucon_technology_19710",
    "electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2",
    "electronic_connector_header_2_54_mm_pitch_housing_4_pin_black_harwin_m20_1060400",
    "electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_gold_harwin_m20_1180042",
    "electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_102a",
    "electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150",
)


def part(index):
    return yaml.safe_load((ROOT / PARTS[index] / "working.yaml").read_bytes())


def find(p, face, shape, style):
    return [f[3:] for f in p.features if f[:3] == (face, shape, style)]


def jst(series, pitch, entry, n, order, length, width, height=None):
    dimensions = dict(length=length, width=width)
    if height:
        dimensions["height"] = height
    return dict(taxonomy_2="connector", taxonomy_3="jst_"+series,
                taxonomy_4=str(pitch).replace(".", "_")+"_mm_pitch", taxonomy_5=entry,
                taxonomy_6=f"{n}_pin", taxonomy_7="white" if entry == "housing" else "",
                manufacturer="JST", part_number_manufacturer=order, dimensions_mm=dimensions)


class TestConnectorProfiles(unittest.TestCase):
    def test_samples_resolve_and_stay_in_bounds(self):
        for i, name in enumerate(PARTS):
            with self.subTest(part=name):
                record = part(i)
                p = resolve(record)
                self.assertIsNotNone(p)
                self.assertEqual(resolve(record), p.validate())
                self.assertEqual({f[0] for f in p.features}, {"plan", "side"})
                self.assertLessEqual(len(p.title), 33)
                self.assertLessEqual(len(p.note), 60)
                self.assertTrue(0 < len(p.reference) <= 50)
                self.assertTrue(0 < len(p.rows) <= 5)
                self.assertIsNone(resolve(dict(record, diagram_geometry_unverified=True)))
                self.assertIsNone(resolve(dict(record, manufacturer="Unrelated manufacturer")))
                self.assertIsNone(resolve(dict(record, dimensions_mm=dict(length=10, width=5))))

    def test_post_stack_and_row_centres(self):
        dual = part(0)
        p = resolve(dual)
        self.assertEqual(p.span[2], "5.08")
        self.assertEqual(p.height, 7.86)
        posts = find(p, "plan", "rect", "metal")
        self.assertEqual(len(posts), 10)
        self.assertAlmostEqual(posts[1][1] - posts[0][1], 1.27)
        self.assertAlmostEqual(posts[2][0] - posts[0][0], 1.27)
        self.assertIsNone(resolve(dict(dual, part_number_manufacturer="FTSH-105-01-F-DV-K")))
        single = part(1)
        p = resolve(single)
        self.assertEqual((p.length, p.width, p.height), (15.24, 2.5, 15))
        self.assertEqual(p.span[2], "12.70 ±0.10")
        self.assertIsNone(resolve(dict(single, dimension_reference={})))
        single["header_dimensions_mm"]["rear_pin"] = 3
        self.assertIsNone(resolve(single))

    def test_ph_body_replaces_only_known_fab_dimensions(self):
        top = part(2)
        p = resolve(top)
        self.assertEqual((p.length, p.width, p.height), (9.9, 4.5, 6))
        self.assertEqual(len(find(p, "plan", "line", "axis")), 4)
        self.assertEqual(top["dimensions_mm"], dict(length=10.31, width=4.91))
        self.assertIsNone(resolve(dict(top, dimension_reference=None)))
        self.assertIsNone(resolve(dict(top, taxonomy_6="8_pin")))
        self.assertIsNone(resolve(dict(top, part_number_manufacturer="B4B-PH-SM4-TB")))
        p = resolve(part(3))
        self.assertEqual((p.length, p.width, p.height), (17.9, 7.6, 4.8))
        self.assertEqual(p.side, "Mating face")
        self.assertEqual(len(find(p, "side", "line", "axis")), 8)

    def test_interlock_and_terminal_positions_are_not_pcb_drills(self):
        block = part(4)
        p = resolve(block)
        self.assertEqual(p.span, (2.15, 54.65, "52.50"))
        self.assertFalse(find(p, "side", "circle", "body"))
        self.assertEqual(len(find(p, "side", "rect", "metal")), 16)
        block["connector_dimensions_mm"]["pcb_hole_diameter"] = 5
        self.assertEqual(resolve(block), p)
        block["connector_dimensions_mm"]["positions"] = 17
        self.assertIsNone(resolve(block))
        p = resolve(part(5))
        self.assertEqual(p.length, 7.5)
        self.assertEqual(p.span, (2.25, 5.75, "3.50"))
        for x, y, r in find(p, "side", "circle", "body"):
            self.assertAlmostEqual(y, 6.2)
            self.assertEqual(r, 1)
        self.assertEqual(len(find(p, "side", "circle", "body")), 2)

    def test_housing_count_limits_and_obsolete_order(self):
        housing = part(6)
        self.assertEqual(resolve(housing).span[2], "7.62")
        for n in (1, 11, 12):
            housing.update(part_number_manufacturer=f"M20-106{n:02d}00", taxonomy_6=f"{n}_pin")
            housing["dimensions_mm"]["length"] = n*2.54+.2
            p = resolve(housing)
            if n == 11:
                self.assertIsNone(p)
            elif n == 1:
                self.assertIsNone(p.span)
            else:
                self.assertEqual(p.span[2], "27.94")

    def test_ph_housing_and_crimp_never_use_pcb_post_geometry(self):
        record = dict(part(6), taxonomy_3="jst_ph", taxonomy_4="2_mm_pitch", manufacturer="JST",
                      taxonomy_7="white",
                      part_number_manufacturer="PHR-4", dimensions_mm=dict(length=9.8, width=6.85, height=4.5))
        self.assertEqual(resolve(record).span[2], "6.00")
        contact = part(7)
        p = resolve(contact)
        self.assertEqual(p.length, 11.7)
        self.assertIn(("Full span", "12.04 REF"), p.rows)
        self.assertEqual(len(find(p, "plan", "rect", "hidden")), 1)
        self.assertIsNone(resolve(dict(contact, taxonomy_9="tin")))
        self.assertEqual(resolve(dict(contact, taxonomy_9="tin", part_number_manufacturer="M20-1180046")), p)

    def test_mating_axis_and_actuator_envelope(self):
        p = resolve(part(8))
        self.assertEqual(find(p, "side", "circle", "body"), [(4.5, 4.5, 3.2)])
        self.assertEqual(find(p, "side", "circle", "metal"), [(4.5, 4.5, 1)])
        fpc = part(9)
        p = resolve(fpc)
        self.assertEqual((p.length, p.width, p.height), (20.2, 5.25, 1.9))
        self.assertEqual(len(find(p, "side", "line", "axis")), 15)
        self.assertEqual(p.span[2], "14.00 REF")
        self.assertIsNone(resolve(dict(fpc, taxonomy_8="top_contact")))
        fpc["dimensions_mm"]["contact_span"] = 15
        self.assertIsNone(resolve(fpc))

    def test_ph_smt_reference_toe_and_known_fab_length(self):
        part = jst("ph", 2, "surface_mount_right_angle", 4, "S4B-PH-SM4-TB", 11.9, 7.6)
        self.assertIsNone(resolve(part))
        part["dimension_reference"] = {"document": "KiCad Connector_JST JST_PH_S4B-PH-SM4-TB_1x04"}
        p = resolve(part)
        self.assertEqual(p.labels["width"], "8.60 REF")
        self.assertEqual(find(p, "plan", "rect", "hidden"), [(0, 0, 11.9, 2.6)])
        self.assertEqual(p.height, 5.5)
        top = jst("ph", 2, "surface_mount_vertical", 16, "B16B-PH-SM4-TB", 35.95, 5)
        self.assertEqual(resolve(top).height, 6.6)
        self.assertIsNone(resolve(jst("ph", 2, "surface_mount_right_angle", 16,
                                      "S16B-PH-SM4-TB", 35.9, 8.6)))

    def test_sh_orders_missing_from_one_column(self):
        side = jst("sh", 1, "surface_mount_right_angle", 20, "SM20B-SRSS-TB", 22, 4.25)
        self.assertEqual(resolve(side).height, 2.9)
        self.assertIsNone(resolve(dict(side, taxonomy_7="black")))
        self.assertIsNone(resolve(jst("sh", 1, "surface_mount_vertical", 20,
                                      "BM20B-SRSS-TB", 22, 2.9)))
        top = jst("sh", 1, "surface_mount_vertical", 16, "BM16B-SRSS-TB", 18, 2.9)
        self.assertEqual(resolve(top).height, 4.25)
        self.assertIsNone(resolve(jst("sh", 1, "surface_mount_right_angle", 16,
                                      "SM16B-SRSS-TB", 18, 4.25)))

    def test_xh_no_boss_and_alternate_pin_rows(self):
        top = jst("xh", 2.5, "through_hole", 4, "B4B-XH-A", 12.4, 5.75)
        self.assertEqual(len(find(resolve(top), "plan", "rect", "metal")), 4)
        self.assertIsNone(resolve(dict(top, part_number_manufacturer="B4B-XH-AM")))
        side = jst("xh", 2.5, "through_hole_right_angle", 4, "S4B-XH-A", 12.4, 11.5)
        self.assertIn(("Row to front", "9.20"), resolve(side).rows)
        self.assertEqual(resolve(side).labels["height"], "6.10 REF")
        self.assertIsNone(resolve(dict(side, part_number_manufacturer="S4B-XH-A-1")))

    def test_active_axes_for_plugged_and_protruding_housings(self):
        plugged = jst("xh", 10, "housing", 2, "XHP-2(10.0)-U", 14.8, 7.75, 5.7)
        self.assertIsNone(resolve(plugged))
        plugged["taxonomy_8"] = "plugged_cavities"
        p = resolve(plugged)
        self.assertEqual(p.span[2], "10.00")
        self.assertEqual(len(find(p, "side", "line", "axis")), 2)
        sh = jst("sh", 1, "housing", 4, "SHR-04V-S-B", 7, 5, 2.8)
        sh["taxonomy_8"] = "with_protrusions"
        self.assertEqual(resolve(sh).span[2], "3.00")
        self.assertIsNone(resolve(dict(sh, part_number_manufacturer="SHR-04V-S")))
        gh = jst("gh", 1.25, "housing", 15, "GHR-15V-S", 20, 5.7, 4.15)
        self.assertEqual(resolve(gh).span[2], "17.50")
