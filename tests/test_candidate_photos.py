"""Offline checks for photographed variants in the original project queue."""
import csv
import importlib.util
import json
from pathlib import Path
import shutil
import sys

import pytest


@pytest.fixture(scope="module")
def verifier():
    relative = Path("queue/project_candidates_2026_12_26/verify.py")
    script = Path(__file__).resolve().parents[1] / relative
    spec = importlib.util.spec_from_file_location("candidate_verify", script)
    module = importlib.util.module_from_spec(spec)
    # The script prepends the repository root when run independently.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(sys, "path", sys.path.copy())
        spec.loader.exec_module(module)
    return module


@pytest.fixture
def rows(verifier):
    with (verifier.BATCH / "queue.csv").open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


@pytest.fixture
def photos(verifier, rows, tmp_path, monkeypatch):
    source = verifier.BATCH / "assembly_photos"
    folder = tmp_path / "assembly_photos"
    folder.mkdir()
    for path in source.iterdir():
        if path.is_file() and path.suffix.lower() in {".json", ".jpg", ".jpeg", ".png"}:
            shutil.copyfile(path, folder / path.name)
    monkeypatch.setattr(verifier, "BATCH", tmp_path)
    return folder


def test_saved_assembly_photos(verifier, rows):
    verifier.verify_assembly_photos(rows)


@pytest.mark.parametrize("change, error", [
    ({"sha256": "0" * 64}, "Changed photo"),
    ({"review_window_px": {"width": 0}}, "Bad review window"),
    ({"review_window_px": {"x": -1}}, "Bad review window"),
    ({"review_window_px": {"height": 100000}}, "Bad review window"),
    ({"review_window_px": {"clockwise_degrees": 45}}, "Bad review window"),
])
def test_photo_integrity(verifier, rows, photos, change, error):
    path = photos / "manifest.json"
    reviews = json.loads(path.read_bytes())
    if "review_window_px" in change:
        reviews[0]["review_window_px"].update(change["review_window_px"])
    else:
        reviews[0].update(change)
    path.write_text(json.dumps(reviews), encoding="utf8")
    with pytest.raises(ValueError, match=error):
        verifier.verify_assembly_photos(rows)


@pytest.mark.parametrize("field, error", [
    ("order", "Candidate source mismatch"),
    ("datasheet_sha256", "Candidate source mismatch"),
    ("photo_sha256", "Candidate has no unique photograph"),
])
def test_alternate_evidence(verifier, rows, photos, field, error):
    path = photos / "candidate_282.json"
    record = json.loads(path.read_bytes())
    other = json.loads((photos / "candidate_291.json").read_bytes())
    record[field] = other["order"] if field == "order" else "0" * 64
    path.write_text(json.dumps(record), encoding="utf8")
    with pytest.raises(ValueError, match=error):
        verifier.verify_assembly_photos(rows)


@pytest.mark.parametrize("rank, prefix", [(282, ""), (291, "electronic_resistor_0603_1000_ohm | ")])
def test_photo_value_cannot_become_literal(verifier, rows, rank, prefix):
    path = verifier.BATCH / "assembly_photos" / f"candidate_{rank}.json"
    rows[rank - 1]["id"] = prefix + json.loads(path.read_bytes())["id"]
    with pytest.raises(ValueError, match=f"Variant used as literal at {rank}"):
        verifier.verify_assembly_photos(rows)


def test_photo_variant_cannot_replace_another_rank(verifier, rows, photos):
    shutil.copyfile(photos / "candidate_291.json", photos / "candidate_282.json")
    with pytest.raises(ValueError, match="Candidate rank mismatch"):
        verifier.verify_assembly_photos(rows)
