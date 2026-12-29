"""Use subprocesses and real sockets so protocol, startup and routing regressions surface."""

import asyncio
import json
import socket
import subprocess
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest
from mcp import Client, StdioServerParameters

from mcp_server.catalog import HERE
from mcp_server.request_log import operation, resource_uri
from mcp_server.web import valid_authority


def test_request_details_are_bounded():
    detail = operation("search_components", {"query": "a\r\nb\x1b" + "x" * 200, "token": "private"})
    assert detail.isprintable() and detail.endswith("...") and len(detail) < 80
    assert "private" not in detail
    assert operation("resolve_bom", {"lines": [{"reference": "private"}]}) == "resolve_bom lines=1"
    assert resource_uri("oomp://components/AX?token=private") == "oomp://components/AX"


def test_lan_authority():
    scope = {"server": ("192.168.1.42", 8899), "headers": [(b"host", b"192.168.1.42:8899")]}
    assert valid_authority(scope, 8899)
    scope["headers"].append((b"origin", b"http://192.168.1.42:8899"))
    assert valid_authority(scope, 8899)
    scope["server"] = ("192.168.1.43", 8899)
    assert not valid_authority(scope, 8899)


def test_lan_hostname():
    scope = {"server": ("192.168.1.221", 8899), "headers": [(b"host", b"oompmcp.bv:8899")]}
    assert valid_authority(scope, 8899)
    scope["headers"].append((b"origin", b"http://oompmcp.bv:8899"))
    assert valid_authority(scope, 8899)
    scope["headers"][1] = (b"origin", b"http://other.bv:8899")
    assert not valid_authority(scope, 8899)
    for host in (b"oompmcp.bv:8900", b"other.bv:8899", b"oompmcp.bv.example:8899"):
        scope["headers"] = [(b"host", host)]
        assert not valid_authority(scope, 8899)


def command(parts):
    return [sys.executable, "-m", "mcp_server", "--parts-dir", str(parts)]


async def exercise(connection, parts=None, auto=False):
    async with Client(connection) as client:
        tools = (await client.list_tools()).tools
        names = {tool.name for tool in tools}
        assert {"search_components", "get_component", "get_pinout", "catalog_summary",
                "get_kicad_assets", "search_symbols", "search_footprints"} <= names
        assert all(tool.annotations.read_only_hint for tool in tools)
        response = await client.call_tool("get_component", {"identifier": "ax"})
        assert not response.is_error
        assert response.structured_content["component"]["id"] == "chip_a"
        assert response.structured_content["component"]["kicad"]["hand_solder"] == "OOMP_HandSolder:chip_a"
        assert "Package:SOIC" not in response.model_dump_json()
        assert (await client.call_tool("search_components", {"limit": -1})).is_error
        assert (await client.list_resources()).resources
        assert (await client.list_resource_templates()).resource_templates
        guide = await client.read_resource("oomp://docs/agent")
        assert "get_component" in guide.contents[0].text
        component = await client.read_resource("oomp://components/chip_a")
        assert json.loads(component.contents[0].text) == response.structured_content
        assert "review_component" in {p.name for p in (await client.list_prompts()).prompts}
        prompt = await client.get_prompt("review_component", {"identifier": "AX"})
        assert "AX" in prompt.messages[0].content.text
        if parts is None:
            return
        bom = await client.call_tool("resolve_bom", {"lines": [{"identifier": "ax", "quantity": 2}]})
        assert bom.structured_content["counts"]["found"] == 1
        data = parts / "chip_a/data"
        data.mkdir()
        (data / "datasheet.pdf").write_bytes(b"%PDF-example")
        sheet = await client.read_resource("oomp://datasheets/chip_a")
        assert sheet.contents[0].mime_type == "application/pdf"
        uri = "oomp://components/chip_a"
        async with client.listen(resource_subscriptions=[uri, "oomp://catalog/summary"]) as sub:
            path = parts / "chip_a/working.yaml"
            record = json.loads(path.read_text())
            record["category"] = "new_category"
            path.write_text(json.dumps(record))
            if not auto:
                update = await client.call_tool("refresh_catalog", {})
                assert update.structured_content["updated"] == 1
            events = aiter(sub)
            received = [await asyncio.wait_for(anext(events), 7) for _ in range(2)]
            assert {str(event.uri) for event in received} == {uri, "oomp://catalog/summary"}
            assert "new_category" in (await client.read_resource(uri)).contents[0].text


def test_stdio(parts):
    cmd = command(parts)
    asyncio.run(exercise(StdioServerParameters(command=cmd[0], args=cmd[1:] + ["stdio"], cwd=HERE.parent,
                                             env={"OOMP_REFRESH_SECONDS": "1"}), parts, auto=True))


def test_desktop_launcher(parts):
    asyncio.run(exercise(StdioServerParameters(
        command=sys.executable, args=[str(HERE / "working.py"), "stdio"],
        env={"OOMP_PARTS_DIR": str(parts)}, cwd=parts.parent,
    )))


def test_cli(parts):
    def run(*args):
        return subprocess.run(command(parts) + list(args), capture_output=True, text=True,
                              cwd=HERE.parent, timeout=45)

    assert "get_component" in {t["name"] for t in json.loads(run("list").stdout)}
    lookup = run("call", "get_component", '{"identifier":"ax"}')
    assert json.loads(lookup.stdout)["component"]["id"] == "chip_a"
    assert json.loads(run("read", "oomp://components/ax").stdout)["component"]["id"] == "chip_a"
    bom = run("call", "export_bom_csv", '{"lines":[{"identifier":"AX","reference":"R1"}]}')
    assert "R1,1,AX,found,chip_a" in json.loads(bom.stdout)["csv"]
    bad = run("call", "search_components", '{"limit":-1}')
    assert bad.returncode and "error" in json.loads(bad.stderr)


def test_http(parts, tmp_path):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    console = tmp_path / "console.log"
    with console.open("wb") as output:
        proc = subprocess.Popen(command(parts) + ["serve", "--host", "127.0.0.1", "--port", str(port)],
                                cwd=HERE.parent, stderr=output, stdout=output)
    try:
        deadline = time.monotonic() + 45
        while True:
            try:
                with urlopen(base + "/health", timeout=2) as response:
                    assert json.load(response)["components"] == 2
                break
            except OSError:
                if proc.poll() is not None or time.monotonic() > deadline:
                    raise
                time.sleep(0.15)
        asyncio.run(exercise(base + "/mcp", parts))
        assert urlopen(base + "/api/resource?uri=oomp://datasheets/chip_a").read() == b"%PDF-example"
        assert b"Component tools" in urlopen(base).read()
        assert json.load(urlopen(base + "/api/tools"))["tools"]
        for audience in ("human", "ai"):
            assert b"OOMP" in urlopen(base + "/docs/" + audience).read()
        call = base + "/api/tools/get_component"
        headers = {"Content-Type": "application/json", "Origin": base}
        req = Request(call, b'{"identifier":"AX"}', headers)
        assert json.load(urlopen(req))["component"]["id"] == "chip_a"
        search = Request(base + "/api/tools/search_components", b'{"query":"chip","limit":1}', headers)
        assert json.load(urlopen(search))["total"] == 2
        for req, status in [
            (Request(call, b"{", headers), 400),
            (Request(call, b"{}", headers), 400),
            (Request(call + "_missing", b"{}", headers), 404),
            (Request(base + "/mcp", headers={"Origin": "https://example.org"}), 403),
            (Request(base, headers={"Host": "untrusted.invalid"}), 403),
        ]:
            with pytest.raises(HTTPError) as error:
                urlopen(req)
            assert error.value.code == status
    finally:
        proc.terminate()
        proc.wait(timeout=15)
    log = console.read_text(errors="replace")
    assert log.count("MCP tools/call get_component identifier=ax -> found AX  [200, ") == 1
    assert "MCP tools/call search_components limit=-1 -> tool error  [200," in log
    assert "MCP resources/read oomp://components/chip_a -> ok" in log
    assert "MCP subscriptions/listen -> MCP error" not in log
    assert "POST /api/tools/search_components query=chip limit=1 -> 1/2 matches" in log
    assert "POST /api/tools/get_component -> error  [400," in log
    assert "GET /mcp -> error  [403," in log
    assert "DO NOT EXPOSE" not in log and "HTTP/1.1" not in log
