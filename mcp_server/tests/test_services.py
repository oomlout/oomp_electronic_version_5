import csv
import hashlib
import io
import json
from types import SimpleNamespace
from decimal import Decimal

import pytest
from mcp.server.mcpserver.exceptions import ResourceError, ToolError

from mcp_server.catalog import catalog
from mcp_server.engineering import value
from mcp_server.evidence import MAX_BYTES
from mcp_server.registry import discover, invoke, read
from mcp_server.web import create_app


@pytest.fixture
def server(parts):
    return discover()


@pytest.fixture
def call(server):
    return lambda name, **args: invoke(server, name, args)


def update(parts, key="chip_a", **fields):
    path = parts / key / "working.yaml"
    raw = json.loads(path.read_text())
    path.write_text(json.dumps({**raw, **fields}))


@pytest.mark.parametrize(("kind", "raw", "expected"), [
    ("resistance", "4R7", "4.7"), ("resistance", "4k7", "4700"),
    ("resistance", "2mΩ", ".002"), ("resistance", "2MΩ", "2000000"),
    ("resistance", "0R", "0"), ("capacitance", "0.1µF", "1e-7"),
    ("voltage", "250 mV", ".25"), ("tolerance", "± 5%", "5"),
])
def test_units(kind, raw, expected):
    assert value(raw, kind) == Decimal(expected)


def test_parameters(parts, call):
    update(parts, taxonomy_1="electronic", taxonomy_2="resistor", taxonomy_3="0603",
           taxonomy_4="4_7_ohm", jlcpcb_selection={"ratings": {"Tolerance": "±1%", "rated_voltage": "25V"}})
    update(parts, "chip_b", taxonomy_1="electronic", taxonomy_2="capacitor", taxonomy_3="0402",
           taxonomy_4="100_nano_farad")
    query = dict(resistance="4R7..5", package="0603", tolerance="..1%", voltage="16V..")
    assert call("search_parameters", **query)["total"] == 1
    assert call("search_parameters", resistance="4k7")["total"] == 0
    assert call("search_parameters", capacitance="0.1uF")["total"] == 1
    assert call("search_parameters", capacitance="0.1uF", voltage="1..")["total"] == 0
    for bad in ("1k..4R7", "10V", "1..2..3", "nan", "1e90"):
        with pytest.raises(ToolError):
            call("search_parameters", resistance=bad)
    result = call("compare_components", identifiers=["AX", "BX", "XX", "ZZ"])
    assert result["rows"]["resistance"] == [4.7, None, None, None]
    assert [r["status"] for r in result["columns"]] == ["found", "found", "ambiguous", "not_found"]
    update(parts, resistance="5 ohm")
    call("refresh_catalog")
    assert call("search_parameters", resistance="0..")["total"] == 0


def test_bom(call):
    lines = [{"identifier": "C123", "reference": "R1, R2", "quantity": 2},
             {"identifier": "PART-1"}, {"identifier": "unknown", "reference": " =X()"},
             {"identifier": "chip_a"}]
    report = call("resolve_bom", lines=lines)
    assert report["line_numbers"] == {"found": [1, 4], "ambiguous": [2], "not_found": [3]}
    assert report["lines"][1]["candidates"] == ["chip_a", "chip_b"]
    rows = list(csv.DictReader(io.StringIO(call("export_bom_csv", lines=lines)["csv"])))
    assert len(rows) == 4 and rows[0]["quantity"] == "2" and rows[0]["reference"] == "R1, R2"
    assert rows[1]["status"] == "ambiguous" and rows[2]["reference"] == "' =X()"
    for invalid in ([], lines * 26, [{"identifier": "AX", "quantity": 0}],
                    [{"identifier": "AX", "quantity": True}], [{"identifier": " "}]):
        with pytest.raises(ToolError):
            call("resolve_bom", lines=invalid)


def test_only_packaged_footprints(parts, server, call):
    expected = "OOMP_HandSolder:chip_a"
    machine = parts.parent / "kicad_libraries/OOMP_MachineSolder.pretty"
    machine.mkdir()
    (machine / "chip_a.kicad_mod").write_text('(footprint "chip_a")')
    component = call("get_component", identifier="AX")["component"]
    refs = component["kicad"]
    assert refs == {"symbol": "Device:Chip", "machine_solder": "OOMP_MachineSolder:chip_a",
                    "hand_solder": expected}
    assert json.loads(read(server, "oomp://components/AX").content)["component"] == component
    assert call("compare_components", identifiers=["AX", "BX"])["rows"]["kicad"][0] == refs
    assert call("get_kicad_assets", identifier="AX")["references"] == refs
    for query in ("Package:SOIC", expected):
        found = call("search_footprints", query=query, variant="hand_solder")
        assert found["items"][0]["reference"] == expected
        assert "Package:SOIC" not in json.dumps(found)
    (machine / "chip_a.kicad_mod").unlink()
    (parts.parent / "kicad_libraries/OOMP_HandSolder.pretty/chip_a.kicad_mod").unlink()
    assert call("refresh_catalog")["updated"] == 1
    refs = call("get_component", identifier="AX")["component"]["kicad"]
    assert refs["hand_solder"] == refs["machine_solder"] == ""
    assert call("search_footprints", query="Package:SOIC")["total"] == 1


def test_exports(parts, call):
    def verify():
        return call("verify_kicad", identifier="AX", variant="hand_solder")

    assert verify()["status"] == "needs_review"
    base = parts / "chip_a/data/kicad"
    (base / "hand_solder").mkdir(parents=True)
    manifest = {"format_version": 1, "oomp_id": "chip_a", "status": "complete", "assets": []}
    for kind, name, source, data in [
        ("symbol", "chip_a.kicad_sym", "Device:Chip",
         '(kicad_symbol_lib (version 1) (symbol "a" (symbol "unit" (pin (number "2")) (pin (number "10")))))'),
        ("hand_solder", "hand_solder/chip_a.kicad_mod", "Package:SOIC",
         '(footprint "a" (version 2) (pad "") (pad "2") (pad "2") (pad "10"))'),
    ]:
        (base / name).write_bytes(data.encode())
        manifest["assets"].append(dict(kind=kind, file=name, source=source, source_sha256="a"*64,
                                       sha256=hashlib.sha256(data.encode()).hexdigest()))
    (base / "manifest.json").write_text(json.dumps(manifest))
    checked = verify()
    assert checked["status"] == "matched"
    for result in (checked, call("get_kicad_assets", identifier="AX")):
        assert "Package:SOIC" not in json.dumps(result)
        assert result["references"]["hand_solder"] == "OOMP_HandSolder:chip_a"
        assert "source" not in result["assets"][1]
    mod = base / "hand_solder/chip_a.kicad_mod"
    mod.write_text('(footprint "a" (version 2) (pad "2") (pad "A1"))')
    result = verify()
    assert result["status"] == "needs_review"
    assert result["pins_without_pads"] == ["10"] and result["pads_without_pins"] == ["A1"]
    assert not result["checks"]["hand_solder"]["sha256_matches"]
    mod.write_text('(footprint "a" (version 2) (pad ""))')
    assert verify()["checks"]["hand_solder"]["error"] == "No numbered pads"
    mod.write_text("(")
    assert "error" in verify()["checks"]["hand_solder"]


def test_missing_install(parts, call, monkeypatch):
    monkeypatch.setenv("OOMP_KICAD_ROOT", str(parts))
    assert call("lookup_kicad_library", identifier="AX")["status"] == "unavailable"


def test_master_revision(parts, call, monkeypatch):
    root = parts.parent / "KiCad"
    library = root / "share/kicad"
    symbols = library / "symbols"
    footprints = library / "footprints/Package.pretty"
    for directory in [root / "bin", symbols, footprints]:
        directory.mkdir(parents=True)
    (root / "bin/kicad-cli.exe").touch()
    symbol = '(symbol "Chip" (property "Value" "Chip"))'
    (symbols / "Device.kicad_sym").write_text(f"(kicad_symbol_lib {symbol})")
    mod = footprints / "SOIC.kicad_mod"
    mod.write_bytes(b"original")
    monkeypatch.setenv("OOMP_KICAD_ROOT", str(root))
    monkeypatch.setattr("subprocess.run", lambda *a, **kw: SimpleNamespace(stdout="10.0"))
    base = parts / "chip_a/data/kicad"
    base.mkdir(parents=True)
    entries = [
        {"source": "Device:Chip", "file": "chip_a.kicad_sym", "kind": "symbol",
         "source_sha256": hashlib.sha256(symbol.encode()).hexdigest()},
        {"source": "Package:SOIC", "file": "hand_solder/chip_a.kicad_mod", "kind": "hand_solder",
         "source_sha256": hashlib.sha256(mod.read_bytes()).hexdigest()},
    ]
    (base / "manifest.json").write_text(json.dumps({
        "format_version": 1, "oomp_id": "chip_a", "status": "complete", "assets": entries}))
    assert call("lookup_kicad_library", identifier="AX")["status"] == "matched"
    mod.write_bytes(b"changed")
    result = call("lookup_kicad_library", identifier="AX")
    assert result["items"][1]["reference"] == "OOMP_HandSolder:chip_a"
    assert "Package:SOIC" not in json.dumps(result)
    assert result["status"] == "needs_review"
    assert [row["status"] for row in result["items"]] == ["matched", "changed"]
    mod.unlink()
    assert call("lookup_kicad_library", identifier="AX")["items"][1]["status"] == "missing"


def test_evidence(parts, server, call):
    update(parts, oomp_datasheet_common_with="chip_b")
    data = parts / "chip_b/data"
    data.mkdir()
    pdf = data / "datasheet.pdf"
    pdf.write_bytes(b"%PDF-example")
    def sheet():
        return call("list_evidence", identifier="AX")["files"]["datasheet"]
    assert sheet()["owner"] == "chip_b"
    uri = sheet()["uri"]
    assert read(server, uri).content == pdf.read_bytes()
    image = data / "working_svg_dimensioned.png"
    image.write_bytes(b"\x89PNG\r\n\x1a\nexample")
    assert read(server, "oomp://drawings/BX/dimensions").content == image.read_bytes()
    pdf.write_bytes(b"bad")
    assert sheet()["status"] == "invalid"
    with pdf.open("wb") as f:
        f.truncate(MAX_BYTES + 1)
    assert sheet()["status"] == "too_large"
    with pytest.raises(ResourceError):
        read(server, uri)
    client = create_app(server).test_client()
    for bad in [uri, "oomp://drawings/AX/working.yaml", "file:///test", "oomp://drawings/BX/datasheet"]:
        assert client.get("/api/resource", query_string={"uri": bad}).status_code == 404


def test_usage(parts, monkeypatch, call):
    index = parts.parent / "index.json"
    monkeypatch.setenv("OOMP_USAGE_INDEX", str(index))
    def lookup():
        return call("where_used", identifier="AX", limit=1)
    assert lookup()["status"] == "unavailable"
    index.write_text("{}")
    assert lookup()["status"] == "invalid_index"
    index.write_text(json.dumps({"schema_version": 1, "usage": {"chip_a": [
        {"project_id": "p", "references": ["U1"], "skip": "private"}, {"project_id": "q"}]}}))
    assert lookup()["items"] == [{"project_id": "p", "references": ["U1"]}]
    assert lookup()["next_offset"] == 1


def test_incremental(parts, call):
    original = catalog()
    assert call("refresh_catalog")["revision"] == 1 and catalog() is original
    (parts / "chip_b/working.yaml").unlink()
    (parts / "new").mkdir()
    (parts / "new/working.yaml").write_text("id: new")
    stats = call("refresh_catalog")
    assert stats["added"] == stats["removed"] == 1 and stats["updated"] == 0
    assert catalog().records["chip_a"] is original.records["chip_a"]
    assert "chip_b" in original.records and "chip_b" not in catalog().records
    assert call("get_component", identifier="XX")["component"]["id"] == "chip_a"
