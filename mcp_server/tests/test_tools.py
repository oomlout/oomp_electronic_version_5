import json

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from mcp_server.catalog import Catalog
from mcp_server.registry import discover, invoke, schemas
from mcp_server.web import create_app


@pytest.fixture
def call(parts):
    server = discover()
    return lambda name, **args: invoke(server, name, args)


def test_identity(call):
    for key in ("chip_a", "ax", "C123", "one  two three", "ONE_TWO_THREE"):
        result = call("get_component", identifier=key)
        assert result["component"]["id"] == "chip_a"
        assert "DO NOT EXPOSE" not in json.dumps(result)
    for code in ("xx", "part-1"):
        result = call("get_component", identifier=code)
        assert result["status"] == "ambiguous" and result["candidates"] == ["chip_a", "chip_b"]
    assert call("get_component", identifier="../../outside")["status"] == "not_found"


def test_search_and_pins(call):
    result = call("search_components", query="chip", category="MCU", limit=1)
    assert result["total"] == 2 and result["next_offset"] == 1
    second = call("search_components", query="chip", limit=1, offset=1)
    assert second["items"][0]["id"] == "chip_b" and second["next_offset"] is None
    assert call("search_components", query="part-1", category="resistor")["total"] == 0
    assert call("search_components", query="C123")["items"][0]["id"] == "chip_a"
    assert call("search_symbols", query="device:chip")["total"] == 2
    assert call("search_footprints", query="soic", variant="hand_solder")["total"] == 2
    assert call("search_footprints", variant="machine_solder")["total"] == 0
    assert [x["number"] for x in call("get_pinout", identifier="ax")["pins"]] == ["2", "10"]
    assert call("get_pinout", identifier="ax", pin="10")["pins"][0]["name"] == "GND"
    assert not call("get_pinout", identifier="bx")["has_pin_data"]
    for args in [{"offset": -1}, {"limit": 0}, {"limit": 51}]:
        with pytest.raises(ToolError):
            call("search_components", **args)


def test_numeric_search_does_not_match_larger_values(parts, call):
    for value in (10000, 100000, 10000000):
        key = f"electronic_resistor_1206_{value}_ohm"
        folder = parts / key
        folder.mkdir()
        (folder / "working.yaml").write_text(f"id: {key}\ncategory: resistor")
    result = call("search_components", query="10000 ohm 1206", category="resistor")
    assert result["total"] == 1
    assert result["items"][0]["id"] == "electronic_resistor_1206_10000_ohm"


def test_manifest(call, parts):
    def lookup():
        return call("get_kicad_assets", identifier="ax")

    assert lookup()["manifest_status"] == "missing"
    base = parts / "chip_a" / "data" / "kicad"
    base.mkdir(parents=True)
    manifest = base / "manifest.json"
    data = {"oomp_id": "bad", "status": "needs_review", "issues": ["check pin 1"],
            "assets": [{"kind": "symbol", "file": "chip_a.kicad_sym"},
                       {"kind": "symbol", "file": "../../working.yaml"}]}
    manifest.write_text(json.dumps(data))
    assert lookup()["manifest_status"] == "invalid"
    data["oomp_id"] = "chip_a"
    manifest.write_text(json.dumps(data))
    result = lookup()
    assert result["manifest_status"] == "needs_review" and "check pin 1" in result["issues"]
    assert len(result["assets"]) == 1 and result["assets"][0]["path"] is None
    (base / "chip_a.kicad_sym").touch()
    assert lookup()["assets"][0]["exists"]
    manifest.write_text("{")
    assert lookup()["manifest_status"] == "invalid"


def test_cache_and_bad_records(parts, tmp_path):
    cache = tmp_path / "test.json"
    cache.write_text("corrupt")
    assert len(Catalog(parts, cache).records) == 2
    (parts / "chip_b" / "working.yaml").unlink()
    record = parts / "chip_a" / "working.yaml"
    record.write_text("id: chip_a\ncategory: changed")
    assert list(Catalog(parts, cache).records) == ["chip_a"]
    assert Catalog(parts, cache).records["chip_a"]["category"] == "changed"
    for bad in ("[", "id: different"):
        record.write_text(bad)
        assert Catalog(parts, cache).errors == ["chip_a"]


def test_new_folder(tmp_path, monkeypatch):
    directory = tmp_path / "extra_functions"
    plugin = directory / "new_feature"
    plugin.mkdir(parents=True)
    (plugin / "working.py").write_text(
        'def working(value: int) -> dict:\n    """A new feature."""\n    return {"value": value + 1}\n')
    monkeypatch.syspath_prepend(str(tmp_path))
    server = discover(directory, "extra_functions")
    assert schemas(server)[0]["name"] == "new_feature"
    assert invoke(server, "new_feature", {"value": 4}) == {"value": 5}
    client = create_app(server).test_client()
    assert client.post("/api/tools/new_feature", json={"value": 7}).json == {"value": 8}
    assert b"new_feature" in client.get("/").data
    (directory / "broken").mkdir()
    (directory / "broken" / "working.py").write_text("pass")
    with pytest.raises(RuntimeError, match="broken"):
        discover(directory, "extra_functions")
