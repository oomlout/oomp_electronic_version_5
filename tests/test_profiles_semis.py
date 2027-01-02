"""Fast in-memory checks of the verified semiconductor drawing profiles."""
import unittest

from helper.dimension.profiles import match as resolve
from helper.dimension.profiles.semis import ORDERS


def fixture(order):
    spec = ORDERS[order]
    p = {"part_number_manufacturer": order, "manufacturer": spec.maker,
         "pins": {f"pin_{i+1}": {"number": str(i+1)} for i in range(spec.pins)}}
    if spec.family == 12:
        p.update(taxonomy_2="diode", taxonomy_4=spec.package)
    elif order == "FQP30N06L" or order == "IRFP4110PBF":
        p.update(taxonomy_2="transistor", taxonomy_3=spec.package)
    else:
        p.update(taxonomy_2="ic", taxonomy_5=spec.package)
    p["dimensions_mm"] = {"lead_pitch": spec.pitch} if spec.pitch else {"lead_width": .32}
    return p


def profile(order):
    return resolve(fixture(order))


def metal(p, face="plan"):
    return [item[3:] for item in p.features if item[0] == face and item[2] == "metal"]


class SemiconductorTests(unittest.TestCase):
    def test_all_order_references_and_extents(self):
        for order in ORDERS:
            with self.subTest(order=order):
                p = profile(order)
                self.assertIsNotNone(p)
                self.assertIs(p.validate(), p)
                self.assertIn(order, p.sources.values())
                self.assertIn("p.", p.reference)
                self.assertLessEqual(len(p.reference), 50)
                self.assertLessEqual(len(p.note), 60)
                self.assertLessEqual(len(p.title), 33)
                self.assertLessEqual(len(p.rows), 5)
                self.assertEqual(p, profile(order))

    def test_holds_and_variant_mismatch(self):
        p = fixture("SN74AHC125DR")
        for conflict in ({"diagram_geometry_unverified": True},
                         {"part_number_manufacturer": "SN74AHC125DWR"},
                         {"manufacturer": "Other"}, {"taxonomy_5": "soic_14_wide"},
                         {"pins": {}}, {"dimensions_mm": {"lead_pitch": .65}},
                         {"dimensions_mm": {"length": 10, "width": 5}},
                         {"dimensions_mm": {}}):
            with self.subTest(conflict=conflict):
                self.assertIsNone(resolve({**p, **conflict}))

    def test_two_row_variants(self):
        # The same soic_16 taxonomy is used for both narrow and wide.
        self.assertAlmostEqual(profile("TCA9534DWR").width, 10.3)
        self.assertAlmostEqual(profile("74HC4052D,653").width, 6)
        for order, n, pitch in (("INA240A1DR", 8, 1.27), ("SN74AHC125DR", 14, 1.27),
                                ("ISD1932SYI", 28, 1.27), ("TPA6138A2PWR", 14, .65)):
            p = profile(order)
            self.assertEqual(len(metal(p)), n)
            self.assertAlmostEqual(p.span[1] - p.span[0], (n//2-1)*pitch)
            self.assertIn("pin 1 lower left", p.plan)

    def test_sheet_revisions_are_distinct(self):
        early = profile("74HC08D,653")
        later = profile("74HC30D,653")
        self.assertIn(("Lead width", "0.36–0.49"), early.rows)
        self.assertIn(("Lead width", "0.31–0.51"), later.rows)
        self.assertEqual(profile("74HC244PW,118").height, 1.1)
        self.assertEqual(profile("SN74HC244PWR").height, 1.2)
        self.assertNotIn("74VHCT125PW,118", ORDERS)
        self.assertNotIn("TLVH431AQDBZR", ORDERS)

    def test_archive_trace_and_explicit_limits(self):
        p = profile("74HC4052PW,118")
        self.assertEqual(p.sources["outline"], "SOT403-1")
        self.assertIn("20", p.reference)
        self.assertRegex(p.sources["evidence_sha256_prefix"], r"^[a-f0-9]{12}$")
        self.assertIn("shared_source_id", profile("74HCT138D,653").sources)
        data = fixture("SN74HC244PWR")
        for bad in ({"exposed_pad_width": 1}, {"maximum_height": 1.1},
                    {"pin_pitch": .5}, {"overall_width": 5.8}, {"body_width": 6.4}):
            with self.subTest(fields=bad):
                self.assertIsNone(resolve({**data, "ic_dimensions_mm": bad}))

    def test_sot_terminal_step_is_distinct_from_pair_span(self):
        item = fixture("LM4040AIM3-2.0/NOPB")
        item["dimensions_mm"]["lead_pitch"] = .95
        p = resolve(item)
        self.assertAlmostEqual(p.span[1]-p.span[0], 1.90)
        self.assertEqual(p.labels["height"], "1.12 MAX")
        self.assertEqual(profile("TPS61040DBVR").labels["height"], "0.90–1.45")
        self.assertEqual(profile("2N7002,215").labels["height"], "0.90–1.10")

    def test_unpaired_sot_leads(self):
        p = profile("74LVC1G17GV,125")
        upper = [x+w/2 for x, y, w, h in metal(p) if y == 0]
        self.assertEqual(len(upper), 2)
        self.assertAlmostEqual(upper[1]-upper[0], 1.90)
        self.assertEqual(len(metal(p)), 5)
        p = profile("BD48K24G-TL")
        upper = [x+w/2 for x, y, w, h in metal(p) if y == 0]
        self.assertEqual(upper, [p.length/2])
        self.assertEqual(len(metal(p)), 3)

    def test_no_mixing_body_and_formed_pitch(self):
        p = fixture("1N5817RLG")
        p["dimensions_mm"].update(lead_pitch=10.16, length=10.96)
        outline = resolve(p)
        self.assertEqual(outline.length, 5.20)
        self.assertIn("MAX", outline.labels["length"])
        self.assertIn(("Each lead", "25.40 MIN"), outline.rows)
        self.assertEqual(len(metal(profile("MM3Z12VT1G"))), 2)
        self.assertEqual(profile("MBR0520LT1G").length, 3.68)

    def test_dip_gauge_and_seat(self):
        for order, count in [("LM386N-1/NOPB", 8), ("SN7406N", 14), ("CD4017BE", 16)]:
            p = profile(order)
            self.assertEqual(len(metal(p)), count)
            self.assertIn("gauge", p.note)
            self.assertEqual(p.labels["height"], "5.08 MAX")
            self.assertIn(("Below seat", "3.18 MIN"), p.rows)

    def test_power_holes_and_front_orientation(self):
        for order, diameter, pitch in [("FQP30N06L", 3.6, 2.54), ("LM317TG", 3.67, 2.54),
                                       ("IRFP4110PBF", 3.61, 5.46)]:
            p = profile(order)
            hole, = (item[3:] for item in p.features if item[1] == "circle")
            self.assertAlmostEqual(hole[0], p.length/2)
            self.assertAlmostEqual(hole[2]*2, diameter)
            self.assertAlmostEqual(p.span[1]-p.span[0], 2*pitch)
            self.assertIn("REF", p.labels["width"])
            self.assertIn("Front", p.plan)

    def test_four_banks_and_thermal_pad(self):
        for order, count in (("RA8875L3N", 100), ("LPC2148FBD64", 64)):
            p = profile(order)
            self.assertEqual(len(metal(p)), count)
            self.assertEqual(p.span[1]-p.span[0], (count//4-1)*.5)
            self.assertIn("Top", p.plan)
        p = profile("STUSB4500QTR")
        self.assertIn("Bottom / pin 1 lower left", p.plan)
        self.assertEqual(len(metal(p)), 25)
        self.assertIn((.65, .65, 2.7, 2.7), metal(p))

    def test_underside_matches_each_published_orientation(self):
        for order, count, a1 in (("MMC5603NJ", 2, "upper right"),
                                 ("AMA3B1KK-KBR-B0", 9, "lower left")):
            p = profile(order)
            self.assertIn("Bottom / A1 " + a1, p.plan)
            self.assertEqual(len(metal(p)), count**2)
            self.assertEqual(len(metal(p, "side")), count)
            self.assertEqual(len({c[0] for c in metal(p)}), count)

    def test_optical_axis_and_untrimmed_limit(self):
        p = fixture("TSOP38238")
        p["dimensions_mm"].update(height=13.35, display_exposed_lead=6.4)
        drawing = resolve(p)
        self.assertEqual(drawing.width, 6.95)
        self.assertIn(("Top to axis", "2.70 REF"), drawing.rows)
        self.assertIn(("Untrimmed", "30.50 ±0.50"), drawing.rows)
