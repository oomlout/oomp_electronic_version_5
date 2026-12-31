from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml

from kicad_agents import component_draft as cd, evidence_registry as registry, ranked_work as work
from kicad_agents.marking_rules import MM3Z_SHA, mm3z_code
from kicad_agents.ranked_batch import setup
from kicad_agents.ranked_intake import ROOT, ranked_batches


def upload(root, first=1101, n=2, board="board"):
    refs = {}
    rows = []
    for rank in range(first, first + n):
        ref = "R" + str(rank)
        refs[ref] = dict(rank=rank, eagle={}, pin_names=[["1", "P"]], pcb_library_id="test",
                         net_conflicts=0, pads=[["1", "smd", "", dict(x=1, y=1), dict(x=0, y=0), None, []]])
        rows.append(dict(rank=rank, component="test", placements=1, where_used={board: [ref]},
                         review_flags=[], values=[], source_fields={}, verify="review"))
    guide = dict(schema_version=1, rank_range=[first, first+n-1], components=rows,
                 summary=dict(candidates=n, distinct_placements=n),
                 evidence={board: dict(format="eagle", original_sha256={}, references=refs)})
    path = root / "upload.json"
    path.write_text(json.dumps(guide))
    return path


def test_launcher_and_integrity(tmp_path):
    path = upload(tmp_path)
    report = setup(tmp_path, path, tmp_path, dry_run=True)
    assert not report["installed"] and report["ranks_with_warnings"] == 2
    assert not (tmp_path / "queue").exists()
    setup(tmp_path, path, tmp_path)
    folder, = ranked_batches(tmp_path)
    with pytest.raises(FileExistsError):
        setup(tmp_path, path, tmp_path)
    writer = tmp_path / "queue/301_600"
    writer.mkdir()
    for source in (ROOT / "queue/301_600").glob("*.py"):
        shutil.copyfile(source, writer / source.name)
    recipes = tmp_path / "source_file/display_render/recipes.json"
    recipes.parent.mkdir(parents=True)
    recipes.write_text("{}")
    before = (folder / "progress.csv").read_bytes()
    for command in (["progress"], ["finish", "--help"]):
        process = subprocess.run([sys.executable, "-B", folder / "run.py", *command], cwd=tmp_path,
                                 env=dict(os.environ, PYTHONPATH=str(ROOT)), capture_output=True)
        assert process.returncode == 0, process.stderr
    assert (folder / "progress.csv").read_bytes() == before
    next(folder.glob("*full.json")).write_bytes(b"{}")
    with pytest.raises(ValueError, match="manifest"):
        ranked_batches(tmp_path)


def test_bad_batch_leaves_no_partial_queue(tmp_path):
    setup(tmp_path, upload(tmp_path), tmp_path)
    with pytest.raises(ValueError, match="consecutive"):
        setup(tmp_path, upload(tmp_path, 1105), tmp_path)
    path = upload(tmp_path, 1103, 1)
    data = path.read_text().replace("R1103", "R1102")
    path.write_text(data)
    with pytest.raises(ValueError, match="Duplicate placement"):
        setup(tmp_path, path, tmp_path)
    path.write_text(data.replace("R1102", "R1103").replace('"schema_version"', '"prior_batch":{"sha256":"bad"},"schema_version"'))
    with pytest.raises(ValueError, match="checksum"):
        setup(tmp_path, path, tmp_path)
    assert len(list((tmp_path / "queue").iterdir())) == 1


def test_research_handoff_and_shared_lock(tmp_path):
    setup(tmp_path, upload(tmp_path), tmp_path)
    folder, = ranked_batches(tmp_path)
    a, b = [work.assign(tmp_path, "claim", name) for name in ("one", "two")]
    assert a["workspace"] != b["workspace"] and a["rank"] == 1101 and b["rank"] == 1102
    assert work.assign(tmp_path, "claim", "three")["claim"] is None
    with pytest.raises(ValueError):
        work.assign(tmp_path, "release", "one", 1102)
    with pytest.raises(ValueError):
        with work.registration(tmp_path, folder, ["1101"], "one"):
            pytest.fail()
    work.assign(tmp_path, "submit", "one", 1101, note="See page 3")
    for worker in ("two", None):
        with pytest.raises(ValueError):
            with work.registration(tmp_path, folder, ["1101"], worker):
                pytest.fail()
    with pytest.raises(RuntimeError, match="active"):
        with work.registration(tmp_path, folder, ["1101"], "one"):
            with work.writer_lock(tmp_path):
                pytest.fail()
    with work.registration(tmp_path, folder, ["1101"], "one"):
        pass
    assert list(work.read_claims(tmp_path / "tmp/ranked_work")) == ["1102"]
    work.assign(tmp_path, "release", "two", 1102)
    assert (tmp_path / b["workspace"]).exists()


@pytest.mark.parametrize("template,package,value,expected", [
    ("mlcc", "0402", "0.1uF", "100_nano_farad"),
    ("mlcc", "0603", "0.75 pF", "0_75_pico_farad"),
    ("resistor", "0603", "12mΩ", "0_012_ohm"),
    ("resistor", "0805", "5.1k", "5100_ohm"),
    ("axial", None, "2M", "2000000_ohm")])
def test_suggestions_and_missing_data(tmp_path, template, package, value, expected):
    part = cd.draft(template, "Test", "X-10", package, value)
    assert part["taxonomy_4"] == expected
    before = deepcopy(part)
    report = cd.review(tmp_path, part)
    assert part == before
    assert report["suggested_id"].endswith(expected + "_test_x_10")
    assert "dimensions_mm.width" in report["drawing_gaps"]
    assert "drawing_handoff" in report["definition_review"][0]
    assert report["marking_for_review"] is None
    assert "package_marking" not in part
    if template == "axial":
        assert "mounting pitch" in report["drawing_gaps"]


def test_offboard_and_alphanumeric_pins():
    part = dict(pcb_mountable=False, dimensions_mm=dict(length=3, width=2, height=1))
    assert cd.drawing_gaps(part) == []
    part.update(pcb_mountable=True, pins={"pin_1": dict(number="A1", name="GND")},
                kicad=dict(hand_solder="Connector:USB", symbol="Connector:USB"))
    assert cd.drawing_gaps(part) == []
    part["pins"]["pin_2"] = part["pins"]["pin_1"]
    assert "pin_2 number/name" in cd.drawing_gaps(part)


def test_ic_taxonomy_pins_and_order(tmp_path):
    part = cd.draft("ic", "NXP", "PCT2075D,118", "SOIC-8", function="sensor",
                    subtype="temperature digital", pin_count=8)
    assert cd.review(tmp_path, part)["suggested_id"] == cd.TEMPLATES["ic"]["example"]
    del part["pins"]["pin_3"]
    assert "pin set for soic_8" in cd.drawing_gaps(part)
    part["taxonomy_6"] = "wrong"
    assert "last regular" in cd.review(tmp_path, part)["definition_review"][0]
    with pytest.raises(ValueError):
        cd.draft("resistor", "A", "1", "0402", "10watts")


def test_markings_and_saved_definitions(tmp_path):
    for template, text in (("axial", "red / black / green / gold"), ("zener", "0N\n.")):
        key = cd.TEMPLATES[template]["example"]
        path = ROOT / "config/zcode_part_details" / key / "working.yaml"
        part = registry.read_meta(path)
        report = cd.review(tmp_path, part, path)
        assert report["suggested_id"] == key and not report["drawing_gaps"] and not report["definition_review"]
        assert report["marking_for_review"]["text"] == text
        part["part_number_manufacturer"] += "A"
        assert cd.review(tmp_path, part, path)["marking_for_review"] is None
    part = cd.draft("zener", "onsemi", "MM3Z12VT1G")
    assert mm3z_code(part, "wrong") is None
    part["taxonomy_4"] = "sod_123"
    assert mm3z_code(part, MM3Z_SHA) is None


def test_exact_recipe_needs_same_identity_and_evidence():
    path = ROOT / "config/zcode_part_details" / cd.TEMPLATES["ic"]["example"] / "working.yaml"
    part = registry.read_meta(path)
    assert cd.review(ROOT, part, path)["marking_for_review"]["text"] == "PCT2075"
    part["manufacturer"] = "Other"
    assert cd.review(ROOT, part, path)["marking_for_review"] is None


def test_registry_matches_bytes_and_preserves_sources(tmp_path):
    key = "electronic_resistor_0603_100_ohm"
    config = tmp_path / "config/zcode_part_details" / key
    source = tmp_path / "parts_source" / key
    rank = tmp_path / "queue/old/evidence/001"
    for folder in (source, config / "research", rank):
        folder.mkdir(parents=True)
    (config / "working.yaml").write_text("manufacturer: Test\npart_number_manufacturer: R-100\n")
    data = b"%PDF-1.7\n"
    for path in (source / "datasheet.pdf", config / "datsheet.pdf"):
        path.write_bytes(data)
    meta = dict(sha256=sha256(data).hexdigest(), source_url="https://example.org/a.pdf",
                acquisition_method="browser", captured_utc="2026-01-01", original_filename="a.pdf")
    (config / "research/capture.yaml").write_text(yaml.safe_dump(meta))
    (rank / "datasheet.json").write_text(json.dumps(dict(meta, pages=3)))
    (rank / "rejected_sample.pdf").write_bytes(b"other")
    (rank / "rejected.pdf").write_bytes(b"old naming")
    result = registry.refresh(tmp_path)
    assert result["files"] == 2 and result["distinct_pdfs"] == 1
    group, = registry.find(tmp_path, ["R100"])
    assert len(group["copies"]) == len(group["sources"]) == 2
    assert all(s["reuse_candidate"] for s in group["sources"])
    part = cd.draft("resistor", "Test", "R-100", "0603", "100")
    report = cd.review(tmp_path, part)
    assert report["same_order"] == [key] and report["existing_ids"] == [key]
    (config / "datsheet.pdf").write_bytes(b"changed")
    (source / "datasheet.pdf").unlink()
    assert not registry.find(tmp_path, ["R100"])
