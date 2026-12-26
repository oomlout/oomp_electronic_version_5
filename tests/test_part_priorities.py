"""Exercise usage, exclusion and ordering without a project checkout."""
import json
from pathlib import Path
import tempfile
import unittest

import action_prioritise_parts as priority


def match(ref, **pcb):
    return {"reference": ref, "pcb": pcb,
            "oomp": {"status": "matched", "oomp_id": "electronic_a"}}


def score(key, status="Gaps", points=94):
    return {"id": key, "status": status, "score": str(points),
            "gaps": "pins" if status == "Review" else "link", "pdf_location": "shared"}


class PriorityTests(unittest.TestCase):
    def test_inventory_and_groups_keep_all_parts_but_exclude_nonwork(self):
        rows = [dict(score(key), family="resistor") for key in ("a", "b", "unused", "queued")]
        rows.append(dict(score("done", "Complete", 100), family="resistor", gaps=""))
        usage = {"a": {"board": 3}, "b": {"board": 1, "other": 1},
                 "queued": {"board": 100}, "done": {"board": 500}}
        work = priority.rank_parts(rows, usage, {"queued"})
        with tempfile.TemporaryDirectory() as tmp:
            priority.add_research_details(work, Path(tmp))
        items = priority.inventory(rows, work, usage, {"queued"})
        self.assertEqual([r["id"] for r in items], ["b", "a", "unused", "done", "queued"])
        self.assertEqual([r["position"] for r in items], list(range(1, 6)))
        self.assertEqual([r["rank"] for r in items], [1, 2, "", "", ""])
        group, = priority.batch_summary(items, usage)
        self.assertEqual((group["projects"], group["placements"]), (2, 5))
        self.assertEqual((group["used_parts"], group["parts"]), (2, 3))

    def test_research_actions_use_known_variant(self):
        task = dict(score("a"), family="capacitor", gaps="pdf, link, reference")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "a"
            folder.mkdir()
            (folder / "working.yaml").write_text(
                "part_number_manufacturer: CL05A475KP5NRNC\npart_number_lcsc: C368809\n")
            priority.add_research_details([task], Path(tmp))
        self.assertIn("CL05A475KP5NRNC", task["first_action"])
        self.assertEqual(task["lcsc"], "C368809")

    def test_only_confirmed_fitted_placements(self):
        rejected = match("R2")
        rejected["oomp"]["accepted"] = False
        tentative = match("R3")
        tentative["oomp"]["status"] = "candidate"
        found = priority.placements({
            "components": [match("R1"), match("R1"), match("R1", source_file="second"),
                           rejected, tentative, match("R4", value=" dnf "),
                           match("R5", exclude_from_bom=True), match(""), match("H1", is_mounting_hole=True)],
            "mounting_hole_items": [match("H2", is_mounting_hole=True)],
        })
        self.assertEqual(found, {"electronic_a": {("", "R1"), ("second", "R1"), ("", "H2")}})

    def test_missing_board_reported_and_bad_data_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            projects = Path(tmp)
            for name in ("oomp_project_a", "oomp_project_b"):
                folder = projects / "parts" / name
                folder.mkdir(parents=True)
                (folder / "working.yaml").touch()
            data = folder / "data/generated_data/project.json"
            data.parent.mkdir(parents=True)
            data.write_text(json.dumps({"components": [match("R1"), match("R2")]}))
            usage, count, missing = priority.board_usage(projects)
            self.assertEqual((count, missing), (1, ["oomp_project_a"]))
            self.assertEqual(usage, {"electronic_a": {"oomp_project_b": 2}})
            data.write_text("{}")
            with self.assertRaisesRegex(ValueError, "project.json"):
                priority.board_usage(projects)

    def test_queue_includes_closed_csv_and_open_intake_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp)
            (queue / "cad.csv").write_text("id,status\nelectronic_a,complete\n")
            (queue / "recommended_parts_ranked.md").write_text(
                "### 1. Part\n### 2–4. Group\n| 3 | live |\n| 4 | no ID |\n", encoding="utf-8")
            (queue / "terra_intake_progress.md").write_text(
                "| 1 | one | electronic_b |\n| 2 | archived | electronic_c |\n"
                "| 3 | live | electronic_a |\n| 4 | unassigned | Not yet assigned |\n")
            (queue / "requests").mkdir()
            for status in ("blocked", "resolved"):
                (queue / "requests" / f"{status}.json").write_text(
                    json.dumps({"status": status, "part": "electronic_" + status}))
            self.assertEqual(priority.queue_ids(queue),
                             ({"electronic_a", "electronic_b", "electronic_blocked"}, ["4"]))

    def test_rank_by_reach_then_quantity_then_status_score_and_id(self):
        rows = [score("queue"), score("done", "Complete", 100), score("broad"),
                score("many"), score("b"), score("a"), score("c", points=80),
                score("review", "Review"), score("unknown", "Review")]
        usage = {r["id"]: {"first": 1} for r in rows}
        usage.update(queue={"first": 500}, done={"first": 500}, broad={"first": 1, "second": 1},
                     many={"first": 100})
        del usage["unknown"]
        result = priority.rank_parts(rows, usage, {"queue"})
        self.assertEqual([r["id"] for r in result], ["broad", "many", "review", "c", "a", "b", "unknown"])
        self.assertEqual([r["rank"] for r in result], [1, 2, 3, 4, 5, 6, ""])
        self.assertEqual(priority.reach(result, usage), (2, 106))
        self.assertIn("shared PDF", result[0]["first_action"])


if __name__ == "__main__":
    unittest.main()
