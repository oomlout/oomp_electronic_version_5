"""Exercise the ranked intake writer without CAD, render or project dependencies."""
import importlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest


@pytest.fixture
def intake(tmp_path, monkeypatch):
    path = Path(__file__).resolve().parents[1] / "queue" / "301_600"
    monkeypatch.syspath_prepend(str(path))
    names = ("check_scenes", "progress", "finish")
    saved = {k: sys.modules.pop(k, None) for k in names}
    try:
        app = importlib.import_module("finish")
        monkeypatch.setattr(app, "ROOT", tmp_path)
        monkeypatch.setattr(app, "HERE", tmp_path)
        monkeypatch.setattr(app, "RECIPES", tmp_path / "recipes.json")
        monkeypatch.setitem(sys.modules, "check_cad", SimpleNamespace(check=lambda *a, **kw: None))
        monkeypatch.setattr(app.subprocess, "run", lambda *a, **kw: None)
        monkeypatch.setattr(app, "indexes", lambda parts, recipes, **kw: ({}, {}))
        def put(name, data):
            dest = tmp_path / name
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_text(json.dumps(data), encoding="utf8")
        put("oomp_301_600_full.json", {"components": [{"rank": 601, "component": "Example"}]})
        put("orders.json", {})
        put("research.json", {})
        put("evidence/601/datasheet.json", {"heading": "X-1", "pages": 2})
        put("recipes.json", {"demo": {"represented_mpn": "X-1", "marking": {
            "policy": "verified_literal", "text": "X\n1", "evidence": {"page": 2, "file": "marking.pdf"}}}})
        (tmp_path / "marking.pdf").write_bytes(b"fixture")
        put("config/zcode_part_details/demo/working.yaml", {"drawing_handoff": {
            "board_evidence": "Check revision", "assembly": "Hold", "marking": "p. 2"}})
        yield app
    finally:
        for name, prior in saved.items():
            sys.modules.pop(name, None)
            if prior is not None:
                sys.modules[name] = prior


@pytest.mark.parametrize("suffix", [".jpg", ".webp", ".png"])
def test_manual_drawing_needs_two_matching_captures(intake, suffix):
    folder = intake.HERE / "evidence" / "601"
    meta = dict(source_url=None, listing="https://example.org/item",
                online_drawing="https://example.org/drawing" + suffix)
    recipe = dict(model=dict(listing_bridge_sha256="bridge"),
                  marking=dict(policy="unmarked_illustration", evidence=dict(page=None)))
    for stem, field in (("product", "listing"), ("pinout", "online_drawing")):
        name = stem + (suffix if stem == "pinout" else ".jpg")
        data = stem.encode()
        (folder / name).write_bytes(data)
        (folder / (stem + ".json")).write_text(json.dumps(dict(
            file=name, url=meta[field], sha256=intake.sha256(data).hexdigest())))
    intake.check_listing(folder, meta, recipe)
    with pytest.raises(ValueError, match="--drawing-id"):
        intake.finish([("601", "X-1")], reviewed_listing=True)
    with pytest.raises(ValueError, match="pinout"):
        intake.check_listing(folder, {**meta, "online_drawing": "https://example.org/other"}, recipe)
    (folder / ("pinout" + suffix)).write_bytes(b"changed")
    with pytest.raises(ValueError, match="pinout"):
        intake.check_listing(folder, meta, recipe)
    with pytest.raises(ValueError, match="separate drawing"):
        intake.check_listing(folder, {**meta, "source_url": "https://example.org/data.pdf"}, recipe)


def test_rank_local_board_review(intake, capsys):
    folder = intake.HERE / "evidence" / "601"
    path = folder / "placement.json"
    review = dict(rank="601", catalogue_id="demo", board_evidence="PC2", assembly="Rotate")
    path.write_text(json.dumps(review))
    intake.finish([("601", "X-1")])
    output = capsys.readouterr().out
    assert "PC2 Rotate" in output and "p. 2" in output and "Check revision" not in output
    for change in (dict(rank="602"), dict(catalogue_id="other"), dict(assembly=" "),
                   dict(marking="new"), dict(board_evidence=42)):
        path.write_text(json.dumps({**review, **change}))
        with pytest.raises(ValueError, match="Invalid placement review"):
            intake.finish([("601", "X-1")], record=True)
    assert json.loads((intake.HERE / "orders.json").read_bytes()) == {}


def test_dry_run_record_and_repeat(intake):
    orders = intake.HERE / "orders.json"
    request = [("601", "X-1")]
    intake.finish(request)
    assert json.loads(orders.read_bytes()) == {}
    intake.finish(request, record=True)
    before = orders.read_bytes()
    assert json.loads(before) == {"601": {"": ["X-1", "X\n1", 2]}}
    intake.finish(request, record=True)
    assert orders.read_bytes() == before


@pytest.mark.parametrize("file,contents", [
    ("research.json", {"601": "Wrong package"}),
    ("orders.json", {"601": {"": ["OTHER", "", 1]}}),
    ("evidence/601/datasheet.json", {"heading": "X-1", "pages": 1}),
    ("evidence/601/datasheet.json", {"heading": "X-2", "pages": 2}),
])
def test_conflict_preserves_orders(intake, file, contents):
    (intake.HERE / file).write_text(json.dumps(contents))
    orders = intake.HERE / "orders.json"
    before = orders.read_bytes()
    with pytest.raises(ValueError):
        intake.finish([("601", "X-1")], record=True)
    assert orders.read_bytes() == before


@pytest.mark.parametrize("policy,text", [("verified_literal", ""), ("unmarked_illustration", "X")])
def test_mismatched_marking_policy(intake, policy, text):
    recipes = json.loads(intake.RECIPES.read_bytes())
    recipes["demo"]["marking"].update(policy=policy, text=text)
    intake.RECIPES.write_text(json.dumps(recipes))
    with pytest.raises(ValueError, match="marking policy"):
        intake.finish([("601", "X-1")], record=True)
    assert json.loads((intake.HERE / "orders.json").read_bytes()) == {}


def test_split_rank_requires_all_orders_and_matching_evidence(intake):
    root = intake.HERE
    folder = root / "evidence/601b"
    folder.mkdir()
    capture = folder / "datasheet.json"
    capture.write_text(json.dumps({"heading": "WRONG", "pages": 2}))
    parts = root / "config/zcode_part_details"
    (parts / "other").mkdir()
    (parts / "other/working.yaml").write_bytes((parts / "demo/working.yaml").read_bytes())
    recipes = json.loads(intake.RECIPES.read_bytes())
    recipes["other"] = dict(recipes["demo"], represented_mpn="X-2")
    request = [("601", "X-1")]
    args = (request, {"601": "Example"}, {}, {}, recipes)
    with pytest.raises(ValueError, match="all variants"):
        intake.select(*args)
    with pytest.raises(ValueError, match="distinct order"):
        intake.select(*args, extra_orders={"b": "X-1"})
    with pytest.raises(ValueError, match="matching recipe and capture for 601b"):
        intake.select(*args, extra_orders={"b": "X-2"})
    capture.write_text(json.dumps({"heading": "X-2", "pages": 2}))
    assert intake.select(*args, extra_orders={"b": "X-2"}) == {
        "601": {"": ["X-1", "X\n1", 2], "b": ["X-2", "X\n1", 2]}}
    for suffixes in (["../"], ["b", "b"]):
        with pytest.raises(ValueError, match="variant suffix"):
            intake.finish(request, record=True, variants=[(s, "X-2", "other") for s in suffixes])
    assert json.loads((root / "orders.json").read_bytes()) == {}


def test_failed_check_does_not_record(intake, monkeypatch):
    def failed(*args, **kwargs):
        raise RuntimeError("bad geometry")
    monkeypatch.setattr(intake.subprocess, "run", failed)
    with pytest.raises(RuntimeError, match="bad geometry"):
        intake.finish([("601", "X-1")], record=True)
    assert json.loads((intake.HERE / "orders.json").read_bytes()) == {}


def test_changed_marking_document_prevents_recording(intake, monkeypatch):
    def change_file(*args, **kwargs):
        (intake.ROOT / "marking.pdf").write_bytes(b"updated")

    monkeypatch.setattr(intake.subprocess, "run", change_file)
    with pytest.raises(RuntimeError, match="Recheck the evidence"):
        intake.finish([("601", "X-1")], record=True)
    assert json.loads((intake.HERE / "orders.json").read_bytes()) == {}
    assert not (intake.HERE / "finish.lock").exists()


def test_concurrent_writer_is_preserved(intake, monkeypatch):
    orders = intake.HERE / "orders.json"
    def concurrent(*args, **kwargs):
        orders.write_bytes(b'{"602": {}}')
    monkeypatch.setattr(intake.subprocess, "run", concurrent)
    with pytest.raises(RuntimeError, match="changed"):
        intake.finish([("601", "X-1")], record=True)
    assert orders.read_bytes() == b'{"602": {}}'
    assert not (intake.HERE / "finish.lock").exists()
