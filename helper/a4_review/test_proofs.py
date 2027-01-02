"""Review the small print set without a CAD installation or catalogue writes."""

from importlib.util import find_spec
from math import hypot
import unittest
from xml.etree import ElementTree as ET

from helper.a4_review import build, resistor, socket
from helper.dimension.a4 import Sheet, GAP, AXIS, GUIDE, DETAIL, OUTLINE, tangent_inset, fit_scale
from helper.label.layout import md5_6


class TestProofs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parts = [build.current_part(build.ROOT / "parts" / module.PART)
                     for module in (socket, resistor)]

    def test_scale_and_clearance(self):
        self.assertLess(AXIS, GUIDE)
        self.assertLess(GUIDE, DETAIL)
        self.assertLess(DETAIL, OUTLINE)
        self.assertEqual(fit_scale(1.6, 0.8, 164, 81), 100)
        self.assertEqual(fit_scale(17.8, 10, 94, 53), 5)
        for radius in (20, 25):
            self.assertAlmostEqual(hypot(radius, tangent_inset(radius) + GAP) - radius, GAP)
        sheet = Sheet()
        sheet.vertical(10, 80, 100, 115, "70")
        self.assertIn('d="M101.8 10L116.6 10"', sheet.elements[0])
        with self.assertRaises(ValueError):
            sheet.horizontal(10, 40, 20, 21, "30")
        with self.assertRaises(ValueError):
            fit_scale(1, 0, 10, 10)

    def test_part_sheets(self):
        for part, module, filename, expected in (
            (self.parts[0], socket, "dc_022b.svg",
             {"Ø8.0 arcs", "6.8", "M8 × 1", "5:1", "NNDTAK", "awkward rain feel glass"}),
            (self.parts[1], resistor, "resistor_0603.svg",
             {"01B", "1.60 ±0.10", "0.45 ±0.10", "100:1", "2D9NBB", "accuse later wise drift"}),
        ):
            with self.subTest(name=filename):
                proof = (build.OUTPUT / filename).read_text(encoding="utf-8")
                doc = ET.fromstring(proof)
                self.assertEqual(doc.get("viewBox"), "0 0 297 210")
                # Reuse only the saved CAD linework. Regenerate every dimension and label.
                view = max((node.get("d") for node in doc.findall("{*}path")), key=len)
                self.assertGreater(len(view), 600)
                current = module.draw(part, view)
                self.assertTrue((expected | {"MD5 ALPHA", "BIP39", "NTS"}).issubset(
                    {node.text for node in ET.fromstring(current).findall("{*}text")}))
                # Keep the old checked-in proofs intact until explicit regeneration.
                if ">MD5-6<" in proof:
                    proof = (proof.replace(">MD5-6<", ">MD5 ALPHA<")
                             .replace(part["md5_6"].upper(), part["md5_6_alpha_upper"])
                             .replace(part["bip_39_3_word_space"], part["bip_39_4_word_space"]))
                self.assertEqual(current, proof)
                with self.assertRaises(ValueError):
                    module.draw(dict(part, id="wrong_part"), view)

    def test_two_label_sizes(self):
        raw = build.label_page(self.parts)
        self.assertEqual(raw, build.label_page(self.parts))
        doc = ET.fromstring(raw)
        ids = [node.get("id") for node in doc.iter() if node.get("id")]
        self.assertEqual(len(ids), len(set(ids)))
        for i, part in enumerate(self.parts):
            for size in ("3x2", "1_5x1"):
                prefix = f"label-{i}-{size}-"
                for key, value in (("bip39", part["bip_39_4_word_space"]),
                                   ("md5-6", part["md5_6_alpha_upper"])):
                    self.assertEqual(doc.find(f".//*[@id='{prefix}{key}']").text, value)
        self.assertEqual(md5_6(self.parts[0]), "NNDTAK")
        with self.assertRaises(ValueError):
            md5_6({"md5_6": "00aa01", "md5": "a"*32})

    @unittest.skipUnless(find_spec("pypdf"), "pypdf required to validate paper size")
    def test_four_landscape_a4_pages(self):
        from pypdf import PdfReader
        pages = PdfReader(build.OUTPUT / "a4_review.pdf").pages
        self.assertEqual(len(pages), 4)
        for page in pages:
            self.assertAlmostEqual(float(page.mediabox.width)*25.4/72, 297, delta=0.02)
            self.assertAlmostEqual(float(page.mediabox.height)*25.4/72, 210, delta=0.02)
