"""Isolated records exercise the audit without rebuilding the catalogue."""
import contextlib
import csv
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import yaml

import action_audit_parts as audit


class PartAuditTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.key = "electronic_resistor_0603_0_ohm"
        self.folder = self.root / "parts" / self.key
        self.data = self.folder / "data"
        self.cad = self.data / "kicad"
        self.cad.mkdir(parents=True)
        self.record = {
            "id": self.key, "taxonomy_1": "electronic", "taxonomy_2": "resistor",
            "taxonomy_3": "0603", "taxonomy_4": "0_ohm", "name_readable": "Zero ohms",
            "md5_6_alpha": "abc123", "bip_39_3_word_array": ["crunch", "unknown", "merry"],
            "dimensions_mm": {"length": 1.6, "width": 0.8},
            "jlcpcb_selection": {"ratings": {"Power": "100 mW"}, "datasheet_pages": [1]},
            "product_url": "https://example.org/item",
        }
        self.manifest = {"oomp_id": self.key, "status": "complete", "assets": []}
        for kind, name in [("symbol", "r.kicad_sym"), ("machine_solder", "r.kicad_mod")]:
            content = kind.encode()
            (self.cad / name).write_bytes(content)
            self.manifest["assets"].append({"kind": kind, "file": name,
                                            "sha256": hashlib.sha256(content).hexdigest()})
        (self.folder / "README.md").write_text(f"# {self.key}\n[PDF](data/datasheet.pdf)")
        (self.folder / "web.yaml").write_text(f"id: {self.key}")
        (self.data / "datasheet.pdf").write_bytes(b"%PDF-1.4\n")
        (self.data / "working_svg_dimensioned.svg").write_text("<svg/>")
        (self.folder / "label_drawer_1_5x1.svg").write_text("<svg/>")

    def result(self):
        (self.folder / "working.yaml").write_text(yaml.safe_dump(self.record))
        (self.cad / "manifest.json").write_text(json.dumps(self.manifest))
        return audit.audit(self.folder)

    def test_generic_part_no_mpn_pins_or_hand_variant_needed(self):
        result = self.result()
        self.assertEqual((result.score, result.status, result.points()), (100, "Complete", (87, 87)))
        self.assertEqual(sum(rule.points for rule in audit.RULES.values()), 100)

    def test_straight_headers_require_exact_numbered_contacts(self):
        prefix = "electronic_connector_header_2_54_mm_pitch_through_hole_"
        pin = {"number": 1, "name": "1", "type": "passive"}
        part = {"id": prefix + "1_pin", "pins": {"pin1": pin}}
        self.assertTrue(audit.pins_ok(part))
        part["id"] = prefix + "3_pin"
        part["pins"]["pin2"] = dict(pin, number=2)
        self.assertFalse(audit.pins_ok(part))
        part["pins"]["pin3"] = dict(pin, number=4)
        self.assertFalse(audit.pins_ok(part))
        part["pins"]["pin3"]["number"] = 3
        self.assertTrue(audit.pins_ok(part))

    def test_shared_source_is_not_a_public_link(self):
        (self.data / "datasheet.pdf").unlink()
        owner = self.root / "parts_source" / "electronic_other"
        owner.mkdir(parents=True)
        (owner / "datasheet.pdf").write_bytes(b"%PDF-1.4")
        (owner / "working.yaml").write_text("id: electronic_other")
        self.record["oomp_datasheet_common_with"] = owner.name
        result = self.result()
        self.assertEqual((result.pdf, result.gaps, result.score), ("shared", ["link"], 94))
        (owner / "working.yaml").write_text("oomp_datasheet_common_with: electronic_third")
        self.assertEqual(self.result().pdf, "missing")
        self.record["oomp_datasheet_common_with"] = "../electronic_other"
        self.assertEqual(self.result().pdf, "missing")

    def test_shared_link_must_match_reviewed_variant_owner_and_pdf(self):
        import shared_datasheets

        (self.data / "datasheet.pdf").unlink()
        owner = self.root / "parts_source/electronic_owner"
        owner.mkdir(parents=True)
        pdf = owner / "datasheet.pdf"
        pdf.write_bytes(b"%PDF-1.4 reference")
        (owner / "working.yaml").write_text("manufacturer: Acme")
        self.record.update(oomp_datasheet_common_with=owner.name, manufacturer="Acme",
                           part_number_manufacturer="R0")
        config = self.root / "config/shared_datasheets.json"
        config.parent.mkdir()
        review = {"manufacturer": "Acme", "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                  "variants": {self.key: {"mpn": "R0", "page": 5}}}
        config.write_text(json.dumps({owner.name: review}))
        link = "../../parts_source/electronic_owner/datasheet.pdf"
        self.assertEqual(shared_datasheets.reviewed_sheet(self.key, self.record, self.root),
                         {"path": link, "page": 5})
        self.assertEqual(self.result().gaps, ["link"])
        readme = self.folder / "README.md"
        readme.write_text(f"# {self.key}\n[PDF]({link})")
        self.assertEqual(self.result().score, 100)
        for field in ("part_number_manufacturer", "manufacturer"):
            with patch.dict(self.record, {field: "Other"}):
                self.assertEqual(self.result().gaps, ["link"])
        pdf.write_bytes(b"%PDF-1.4 new edition")
        self.assertEqual(self.result().gaps, ["link"])

    def test_shared_variant_on_hold_stays_open(self):
        from shared_datasheets import reviewed_sheet
        owner = self.root / "parts_source/electronic_owner"
        owner.mkdir(parents=True)
        (owner / "working.yaml").write_text("manufacturer: Acme")
        (owner / "datasheet.pdf").write_bytes(b"%PDF-1.4")
        self.record.update(oomp_datasheet_common_with=owner.name, manufacturer="Acme",
                           part_number_manufacturer="R0")
        config = self.root / "config/shared_datasheets.json"
        config.parent.mkdir()
        config.write_text(json.dumps({owner.name: {
            "manufacturer": "Acme", "sha256": hashlib.sha256(b"%PDF-1.4").hexdigest(),
            "variants": {self.key: {"mpn": "R0", "hold": "Missing order code"}}}}))
        self.assertEqual(reviewed_sheet(self.key, self.record, self.root), {"hold": "Missing order code"})
        (owner / "working.yaml").write_text("oomp_datasheet_common_with: electronic_third")
        self.assertEqual(reviewed_sheet(self.key, self.record, self.root), {})

    def test_bad_files_are_visible_even_with_complete_manifest(self):
        (self.data / "datasheet.pdf").write_bytes(b"<html>access denied</html>")
        (self.cad / "r.kicad_sym").write_bytes(b"changed")
        (self.folder / "web.yaml").write_text("id: wrong")
        result = self.result()
        self.assertEqual(set(result.gaps), {"pdf", "link", "symbol", "web"})
        self.assertEqual(result.status, "Review")

    def test_public_sheet_and_cited_page_do_not_replace_local_pdf(self):
        (self.data / "datasheet.pdf").unlink()
        url = "https://example.org/drawing.pdf"
        self.record["dimension_reference"] = {"datasheet_url": url, "pdf_page": 3}
        self.record["jlcpcb_selection"].pop("datasheet_pages")
        (self.folder / "README.md").write_text(f"# {self.key}\n[Drawing]({url})")
        self.assertEqual(self.result().gaps, ["pdf"])
        intake = self.root / "config/zcode_part_details" / self.key
        intake.mkdir(parents=True)
        (intake / "datsheet.pdf").write_bytes(b"%PDF-1.7")
        self.assertEqual(self.result().status, "Complete")

    def test_legacy_indicator_and_orderable_led_have_different_requirements(self):
        self.key = "electronic_led_0603_red"
        self.folder = self.folder.rename(self.folder.with_name(self.key))
        self.cad = self.folder / "data/kicad"
        self.manifest["oomp_id"] = self.key
        self.record.update(id=self.key, taxonomy_2="led", taxonomy_4="red")
        result = self.result()
        self.assertIn("pins", result.gaps)
        self.assertNotIn("supplier", result.checks)
        self.assertNotIn("spec", result.checks)
        self.assertFalse(audit.GENERIC_LED.fullmatch("electronic_led_0603_red_acme_xyz"))
        self.assertFalse(audit.GENERIC_LED.fullmatch("electronic_led_0603_rgb"))

    def test_passive_specs_need_more_than_a_value(self):
        self.record.pop("jlcpcb_selection")
        self.assertEqual(self.result().gaps, ["spec", "reference"])
        key = "electronic_capacitor_0603_100_nano_farad"
        self.assertFalse(audit.spec_ok({}, "capacitor", key))
        self.assertTrue(audit.spec_ok({"electrical": {"rated_voltage": "50 V"}}, "capacitor", key))

    def test_partial_approval_and_exemption_are_distinct(self):
        self.manifest.update(status="partial_approved", assets=self.manifest["assets"][:1])
        self.assertEqual(self.result().gaps, ["footprint", "manifest"])
        self.manifest.update(status="not_applicable", reason="Off board", assets=[])
        self.assertIn("symbol", self.result().gaps)
        self.record["kicad"] = {"applicability": "not_applicable"}
        self.assertNotIn("symbol", self.result().checks)
        self.manifest["oomp_id"] = "other"
        self.assertIn("symbol", self.result().gaps)

    def test_incomplete_or_duplicate_ic_pins(self):
        pins = {str(n): {"number": n, "name": "signal", "type": "input"} for n in range(1, 9)}
        part = {"taxonomy_2": "ic", "taxonomy_5": "soic_8", "pins": pins}
        self.assertTrue(audit.pins_ok(part))
        pins["8"]["number"] = "1"
        self.assertFalse(audit.pins_ok(part))
        del pins["8"]
        self.assertFalse(audit.pins_ok(part))

    def test_invalid_fields_and_unreadable_files(self):
        self.record.update(dimensions_mm={"length": True, "width": 0}, name_readable="TBD",
                           taxonomy_4="wrong", distributors=[None], product_url="unknown")
        result = self.result()
        self.assertEqual(set(result.gaps), {"record", "dimensions", "name", "supplier"})
        self.assertEqual(result.status, "Invalid")
        (self.folder / "working.yaml").write_text("bad: [")
        result = audit.audit(self.folder)
        self.assertEqual((result.score, result.status), (0, "Invalid"))
        self.assertIn("working.yaml", audit.detail(result))

    def test_sample_csv_and_redirect(self):
        self.result()
        other = self.folder.parent / "electronic_connector_jst_ph_example"
        other.mkdir()
        (other / "working.yaml").write_text("[]")
        alias = self.folder.parent / "moved"
        alias.mkdir()
        (alias / "README.md").write_text(f"Moved [here](../{other.name}/README.md)")
        path = self.root / "audit.csv"
        with patch.object(audit, "ROOT", self.root), contextlib.redirect_stdout(io.StringIO()):
            audit.main(["--sample", "2", "--csv", str(path)])
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual([r["id"] for r in rows], [other.name, self.key])
            self.assertEqual(rows[1]["mpn"], "n/a")
            audit.main(["--family", "resistor", "--markdown", str(self.root / "report.md")])
            self.assertIn("100/100", (self.root / "report.md").read_text())
