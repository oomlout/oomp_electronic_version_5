"""Offline checks for handoffs between ranked intake and Make All."""
import csv
import hashlib
import json
import runpy
import sys

import pytest

from kicad_agents import ranked_intake as intake
from kicad_agents import ranked_status as status


def test_future_writer_cannot_fall_back_to_the_first_batch(monkeypatch):
    monkeypatch.setenv("OOMP_RANKED_BATCH", "future")
    with pytest.raises(ValueError, match="Unsupported ranked writer batch"):
        runpy.run_path(str(intake.ROOT / "queue/301_600/check_scenes.py"))


def register(root, name, rank, ref, **changes):
    folder = root / "queue" / name
    folder.mkdir(parents=True)
    component = dict(rank=rank, component="test", placements=1, where_used={"board": [ref]},
                     review_flags=[], values=[], source_fields={})
    guide = dict(components=[component], evidence={"board": {"references": {ref: {"rank": rank}}}})
    (folder / "oomp_example_full.json").write_text(json.dumps(guide))
    row = dict(rank=rank, component="test", placements=1, status="pending", order="", assembly="",
               board_review="", catalogue_id="", definition="", policy="", model="", page="",
               sha256="", datasheet="", symbol="", footprint="")
    row.update(changes)
    site = dict(rank=rank, board="board", reference=ref, layout="one", eagle_identity="consistent",
                net_conflicts=0, assembly="unspecified", board_hash="match", schematic_hash="match")
    for filename, record in (("progress.csv", row), ("references.csv", site)):
        with (folder / filename).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=record)
            writer.writeheader()
            writer.writerow(record)
    return folder


def prepared(key, **changes):
    return dict(status="scene prepared", catalogue_id=key, order="ABC", symbol="", footprint="", datasheet="",
                definition=f"config/zcode_part_details/{key}/working.yaml", page="1",
                sha256=hashlib.sha256(b"test").hexdigest()) | changes


def test_drawing_checks_before_build(tmp_path):
    key = "electronic_ic_test"
    item = prepared(key)
    register(tmp_path, "sample", 1234, "U1", **item)
    path = tmp_path / item["definition"]
    path.parent.mkdir(parents=True)
    path.write_text("taxonomy_2: ic\n")
    result, groups, _ = status.audit(tmp_path, drawings=True)
    assert result["drawing_inputs_checked"]
    for issue in ("input_review", "pins", "envelope", "selection", "mounting"):
        assert groups["drawing_" + issue] == {key}


def test_future_queues_choose_first_pending_by_rank(tmp_path, monkeypatch, capsys):
    register(tmp_path, "alpha", 2200, "R3")
    register(tmp_path, "zzz", 1101, "R2")
    register(tmp_path, "first", 1, "R1", status="research")
    monkeypatch.setattr(intake, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["ranked_intake", "--summary"])
    intake.main()
    result = json.loads(capsys.readouterr().out)
    assert result["next_pending"] == 1101
    assert list(result["batches"]) == ["first", "zzz", "alpha"]
    assert result["placements"] == 3


@pytest.mark.parametrize("rank,ref,error", [(1, "J2", "Rank 1"), (2, "J1", "Duplicate placement")])
def test_overlap_is_a_stop_not_a_reuse(tmp_path, rank, ref, error):
    register(tmp_path, "a", 1, "J1")
    register(tmp_path, "b", rank, ref)
    with pytest.raises(ValueError, match=error):
        status.audit(tmp_path)


def test_unregistered_input_is_visible(tmp_path):
    folder = register(tmp_path, "a", 1, "J1")
    (folder / "progress.csv").unlink()
    with pytest.raises(ValueError, match="missing progress.csv"):
        status.audit(tmp_path)


def test_distinguishes_id_reuse_order_collision_and_board_references(tmp_path):
    register(tmp_path, "a", 1, "J1", **prepared("electronic_a"))
    register(tmp_path, "b", 2, "J2", **prepared("electronic_a"))
    register(tmp_path, "c", 3, "J3", **prepared("electronic_b"))
    register(tmp_path, "d", 4, "J4", status="catalogue reference", catalogue_id="electronic_c",
             definition="config/zcode_part_details/electronic_c/working.yaml")
    summary, groups, ranks = status.audit(tmp_path)
    assert summary["distinct_ids"] == 3
    assert groups["reused_id"] == {"electronic_a"}
    assert groups["same_order_multiple_ids"] == {"electronic_a", "electronic_b"}
    assert groups["board_reference"] == {"electronic_c"}
    assert ranks["electronic_a"] == [1, 2]


def test_split_variants_keep_empty_values_and_reject_swapped_ids():
    a, b = prepared("electronic_a"), prepared("electronic_b", order="DEF", symbol="LED")
    row = {k: a[k] + " | " + b[k] for k in a} | dict(rank=82, status="scene prepared")
    assert [v["symbol"] for v in status.variants(row)] == ["", "LED"]
    with pytest.raises(ValueError, match="misaligned"):
        list(status.variants(row | {"page": "1"}))
    with pytest.raises(ValueError, match="definition"):
        list(status.variants(row | {"catalogue_id": "electronic_b | electronic_a"}))


def test_listing_has_its_own_hash_and_does_not_require_pdf(tmp_path):
    key = "electronic_example"
    row = prepared(key, page="")
    folder = register(tmp_path, "a", 1, "J1", **row)
    source = tmp_path / row["definition"]
    source.parent.mkdir(parents=True)
    source.write_bytes(b"test")
    part = tmp_path / "parts" / key
    part.mkdir(parents=True)
    (part / "working.yaml").write_text("id: electronic_example")
    _, groups, _ = status.audit(tmp_path, evidence=True, publication=True)
    assert groups["missing_receipt"] == {key}
    assert "pdf_not_published" not in groups
    receipt = folder / "evidence/001/listing.json"
    receipt.parent.mkdir(parents=True)
    receipt.write_text("{}")
    source.write_bytes(b"changed")
    _, groups, _ = status.audit(tmp_path, evidence=True)
    assert groups["source_hash_changed"] == {key}
    assert groups["receipt_review"] == {key}


def test_variant_receipt_must_cover_the_selected_order_and_page(tmp_path):
    item = prepared("electronic_a", page="3")
    definition = tmp_path / item["definition"]
    definition.parent.mkdir(parents=True)
    definition.touch()
    definition.with_name("datsheet.pdf").write_bytes(b"test")
    receipt = tmp_path / "evidence/302b/datasheet.json"
    receipt.parent.mkdir(parents=True)
    meta = dict(heading="ABC", listing="https://example.org", sha256=item["sha256"], pages=3)
    for change in ({}, {"heading": "DEF"}, {"pages": 2}, {"sha256": "0" * 64}):
        receipt.write_text(json.dumps(meta | change))
        issues = list(status.evidence_issues(tmp_path, tmp_path, 302, item, "b"))
        assert issues == (["receipt_review"] if change else [])


def test_local_evidence_and_shared_indexes_are_independent(tmp_path):
    key = "electronic_example"
    row = prepared(key, symbol="Connector:J")
    register(tmp_path, "one", 1, "J1", **row)
    source = tmp_path / row["definition"]
    source.parent.mkdir(parents=True)
    source.touch()
    source.with_name("datsheet.pdf").write_bytes(b"test")
    part = tmp_path / "parts" / key
    (part / "data/kicad").mkdir(parents=True)
    (part / "working.yaml").write_text("id: electronic_example")
    (part / f"data/kicad/{key}.kicad_sym").touch()
    nav = tmp_path / "navigation"
    nav.mkdir()
    (nav / "README.md").write_text(f"[Example](../parts/{key}_other)")
    library = tmp_path / "kicad_libraries"
    library.mkdir()
    (library / "manifest.json").write_text(json.dumps({"parts": [{"oomp_id": key}], "entries": []}))
    _, groups, _ = status.audit(tmp_path, evidence=True, publication=True)
    assert "source_hash_changed" not in groups
    assert "missing_source" not in groups
    assert "machine_solder_not_built" not in groups
    assert groups["symbol_not_packaged"] == groups["navigation_missing"] == groups["pdf_not_published"] == {key}
    (nav / "README.md").write_text(f"[Example](../parts/{key}/README.md)")
    assert status.publication_indexes(tmp_path)[0] == {key}
