# OOMP component server

Search local OOMP parts, look up pins and check KiCad files from a browser, shell or MCP client. The service reads generated parts without changing the catalogue. It runs independently of Parts Explorer and KiCad.

[AI guide](AI.md) · [Design, research and roadmap](IMPLEMENTATION.md) · [Verification](VERIFICATION.md)

## Start on Windows

Use PowerShell from the checkout root. Python 3.12 is the tested version. Run these setup commands once.

```powershell
python -m venv mcp_server/.venv
$py = '.\mcp_server\.venv\Scripts\python.exe'
& $py -m pip install -r mcp_server/requirements.txt
& $py -m mcp_server call catalog_summary
```

The last command builds the optional local cache. Allow up to a few minutes for the first full scan. Warming it before starting a desktop MCP client helps avoid first-call timeouts.

```powershell
.\mcp_server\.venv\Scripts\python.exe -m mcp_server serve
```

Open [Component tools](http://127.0.0.1:8899/). Choose **search_components**, enter `C14877` in **query** and run the lookup. Use the returned ID or short code in **get_component**, **get_pinout** and **get_kicad_assets**. The result pane shows the exact JSON available to scripts.

On the local network, double-click [action_start_server_mcp.bat](../action_start_server_mcp.bat) in the checkout root and open [http://oompmcp.bv:8899/](http://oompmcp.bv:8899/). Connect MCP clients to `http://oompmcp.bv:8899/mcp`. Local DNS must point `oompmcp.bv` to the server's current LAN IPv4 address. You can also use that IP directly. The service checks the hostname, port and browser origin.

After setup, you can also double-click [start_server.bat](start_server.bat) on Windows. Keep the window open. Stop a foreground server with Ctrl+C. Restart after changing function code. Changes to generated parts are picked up automatically. To use another port append `--port 5710` to `serve` and change client URLs accordingly. On macOS or Linux use `mcp_server/.venv/bin/python` in place of the Windows interpreter.

The server console summarizes each HTTP request with the client address, operation, selected arguments, outcome, HTTP status and elapsed time. A search shows the number returned and the total matches. A tool error can still have HTTP status 200. Search terms and identifiers are visible in the console. BOM requests show counts only.

```text
127.0.0.1  MCP tools/call search_components query=resistor limit=5 -> 5/42 matches  [200, 8 ms]
```

### Troubleshoot access from another device

Open `http://127.0.0.1:8899/health` on the server machine first. If it fails, check that the process is still running and start it if needed. Then open `http://<server-ip>:8899/health` from the other device using the current Wi-Fi IPv4 address. Use plain HTTP. A successful check on the server itself does not test inbound firewall rules.

If only the other device fails, check the active Windows network profile and inbound firewall rules for the Python executable owning the listener. An explicit TCP block overrides an allow rule. Keep access limited to the trusted subnet. Also check that the devices share a network that permits traffic between clients.

## Connect an assistant

For a client supporting Streamable HTTP, start the server above and add `http://127.0.0.1:8899/mcp` as the MCP endpoint. Use the root URL for browsing. The MCP endpoint expects protocol requests.

For a client that starts its own stdio subprocess, use the following example for this Windows checkout. Adjust absolute paths as needed. No HTTP process is required. The launcher also works for clients without a working-directory setting.

```json
{
  "mcpServers": {
    "oomp-components": {
      "command": "C:/gh/oomp_electronic_version_5/mcp_server/.venv/Scripts/python.exe",
      "args": ["C:/gh/oomp_electronic_version_5/mcp_server/working.py", "stdio"]
    }
  }
}
```

Where supported, set the working directory to the repository root and use `["-m", "mcp_server", "stdio"]`. Keep stdout available for MCP. Clients supporting resources can read `oomp://docs/agent` and `oomp://components/2LLNC`. The **review_component** prompt guides an assistant through a part review.

## Direct CLI and Flask API

```powershell
$py = '.\mcp_server\.venv\Scripts\python.exe'
& $py -m mcp_server list
& $py -m mcp_server call catalog_summary
'{"query":"10000 ohm 1206","category":"resistor","limit":3}' | & $py -m mcp_server call search_components -
'{"identifier":"dress bitter caught"}' | & $py -m mcp_server call get_component -
'{"identifier":"2LLNC","pin":"1"}' | & $py -m mcp_server call get_pinout -
'{"identifier":"2LLNC"}' | & $py -m mcp_server call get_kicad_assets -
Invoke-RestMethod http://127.0.0.1:8899/health
Invoke-RestMethod http://127.0.0.1:8899/api/tools/get_component -Method Post -ContentType 'application/json' -Body '{"identifier":"C14877"}'
```

`call` accepts a JSON object as one argument or `-` to read it from stdin. Success writes JSON to stdout. Invalid requests exit nonzero. A lookup with no match is a successful request with a `not_found` outcome. Use [live schemas](http://127.0.0.1:8899/api/tools) to see available parameters. Send a JSON object to `POST /api/tools/<name>`. Invalid arguments return HTTP 400 and unknown tools return 404.

| Tool | Use |
| --- | --- |
| catalog_summary | Check category counts and invalid records. |
| search_components | Search all terms or browse an exact category. Use next_offset for another page. |
| get_component | Resolve an exact ID, short code including legacy codes, three words, MPN or supplier code. Check candidates if ambiguous. |
| get_pinout | Read all recorded pins or a single pin by number. |
| get_kicad_assets | Check declared references, manifest status, issues and local files. |
| search_symbols | Find catalogue entries by KiCad symbol substring. |
| search_footprints | Find footprint references by substring and optional solder variant. |
| search_parameters | Filter by category, package and numeric ranges. |
| compare_components | Compare two to eight components side by side, with one column per input. |
| resolve_bom | Resolve up to 100 rows and group their original line numbers by outcome. |
| export_bom_csv | Return all lines as CSV. The browser provides a **Download CSV** link. |
| verify_kicad | Check exported file hashes, reference names and pin and pad numbers for one solder variant. |
| lookup_kicad_library | Compare original KiCad source hashes against the local installation. |
| list_evidence | List local drawings and datasheets. Open available files from the result pane. |
| where_used | Page through recorded project links, quantities and references. |
| refresh_catalog | Rescan generated parts for this process and report changes. |

## Selection and BOM review

Use **search_parameters** with package `1206` and resistance `10k`. Add tolerance `..1%` to keep parts with a recorded tolerance of at most 1%. Values come from component fields, selected JLCPCB ratings and generated taxonomy. Missing or conflicting numeric values cannot satisfy a filter. A voltage can describe different limits across categories. Check what it means in the datasheet.

- A single number is an exact match. Use inclusive ranges such as `4k7..10k`, `16V..` or `..5%`. Plain numbers use ohms, farads, volts or percentage points. Prefixes are case-sensitive. `4R7` means 4.7 ohms, `4k7` means 4700 ohms, `m` means milli and `M` means mega. Both `100nF` and `0.1uF` specify the same capacitance.
- Package matching uses the full recorded package, ignoring spaces, hyphens, underscores and case. Keep leading zeroes. Use **compare_components** to see recorded package strings.
- In the browser paste only the array into a JSON array field. The CLI takes the whole object. The example below includes a deliberately missing part so you can see how unresolved lines are preserved.

```powershell
'{"resistance":"10k","package":"1206","tolerance":"..1%"}' | & $py -m mcp_server call search_parameters -
'{"identifiers":["C17902","C1489"]}' | & $py -m mcp_server call compare_components -
$bom = '{"lines":[{"identifier":"C17902","reference":"R1, R2","quantity":2},{"identifier":"unknown-part","reference":"U1"}]}'
$bom | & $py -m mcp_server call resolve_bom -
($bom | & $py -m mcp_server call export_bom_csv - | ConvertFrom-Json).csv | Set-Content -Encoding utf8 bom.csv
```

Quantities default to one and must be integers from 1 to 1,000,000. CSV cells that could start a spreadsheet formula receive a leading apostrophe. The JSON resolution preserves the original input.

## Evidence and projects

Run **list_evidence** with `2LLNC`. Available resources include dimensions, assembly pin labels, the first symbol unit and the machine footprint. Local PDFs can come from a recorded shared component. The result identifies the file owner. Local evidence must have a matching PNG or PDF header and be at most 4 MiB. External datasheet links are returned without fetching them.

```powershell
& $py -m mcp_server read oomp://components/2LLNC
Invoke-WebRequest 'http://127.0.0.1:8899/api/resource?uri=oomp://drawings/2LLNC/symbol' -OutFile symbol.png
'{"identifier":"2LLNC"}' | & $py -m mcp_server call where_used -
```

The `read` command writes raw content to standard output. Use a binary-safe shell for images and PDFs. The web equivalent is `GET /api/resource?uri=<encoded URI>`. The server reads the sibling `oomp_electronic_project_version_5/usage/index.json` when available. Set `OOMP_USAGE_INDEX` to a local schema version 1 index to override it or to enable usage with an alternate parts directory. Missing or invalid indexes are reported separately from zero recorded projects.

## KiCad handoff

Try `ATmega328P-AU`. The machine footprint is `OOMP_MachineSolder:electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au`. The symbol remains `MCU_Microchip_ATmega:ATmega328P-A`. Use the exact footprint returned for the desired solder variant. An empty value indicates a missing packaged footprint. Check manifest issues and pin mapping before use.

The server indexes `OOMP_MachineSolder.pretty` and `OOMP_HandSolder.pretty` in the `kicad_libraries` directory beside the parts root. Register them in KiCad under those nicknames without the `.pretty` suffix. Footprint search accepts upstream library terms for discovery. All placement references use the packaged OOMP names. The original source names stay internal for provenance checks. Changes to the set of packaged footprints appear after the next catalogue refresh.

Run **verify_kicad** with `2LLNC` and `machine_solder`. The tool checks the selected exports against the manifest, parses files up to 4 MiB, compares numbered pads and symbol pins as sets and checks recorded pin numbers when available. Empty mechanical pads are ignored. Repeated pads can share a number. A match still requires manual review of pin functions, orientation, dimensions and electrical limits. Select `hand_solder` separately if needed.

**lookup_kicad_library** uses this checkout's Windows KiCad discovery, or set `OOMP_KICAD_ROOT` to the installation folder containing `bin/kicad-cli.exe` and the official libraries. The server runs the local CLI version command and checks expanded master symbols and original footprint bytes using the generator's hashing rules. An unavailable installation leaves the catalogue and exported-file checks usable. The client machine can have different libraries.

## Add a capability in one folder

Create `mcp_server/functions/describe_code/working.py` with the following contents and restart. The folder supplies the public name. No registration file or shared import changes are needed.

```python
from mcp_server.catalog import Identifier, catalog


def working(identifier: Identifier) -> dict:
    """Return the canonical short code for one exact identifier."""
    record, error = catalog().resolve(identifier)
    if error:
        return error
    return {"id": record["id"], "short_code": record["short_code"]}
```

Use lower-case snake_case, up to 64 characters. Give the function a docstring and typed parameters. Use a dictionary result for a tool. The browser supports strings, integer inputs, string enums and JSON arrays. For a prompt set `PROMPT = True` in the folder's module and return prompt text. For a resource set `URI` and `MIME` as in `functions/agent_guide/working.py`. URI placeholders map to function parameters. Helper files may stay beside working.py. Only install trusted local code. All tools are advertised as read-only and must honor that contract.

## Operation and tests

- The server listens on `0.0.0.0:8899` by default, including localhost and all IPv4 network interfaces. Anyone who can reach this port can read the catalogue without authentication. Use it on a trusted closed network. For loopback only, run `serve --host 127.0.0.1`. Flask serves the UI and JSON API, and the official SDK serves MCP under the same Uvicorn listener.
- The default snapshot uses `parts/*/working.yaml`. The web and stdio services rescan every 60 seconds. Set `OOMP_REFRESH_SECONDS` to a nonnegative integer, with zero disabling automatic rescans. Use **refresh_catalog** on the connected server for an immediate scan. A standalone CLI call has its own process. Only changed YAML files are reparsed using sizes and timestamps. The default cache lives in `mcp_server/.cache/`. If timestamps and sizes were preserved through a replacement, remove `catalog.json` while stopped and rebuild. Manifest and file availability checks happen at lookup time.
- MCP clients supporting protocol 2026-07-28 can use `subscriptions/listen` for `oomp://catalog/summary` and canonical `oomp://components/{id}` URIs. Refetch after an event or reconnection. Revisions are process-local. Changes to drawings, PDFs, the usage index or installed libraries alone do not generate events.
- Set `OOMP_PARTS_DIR` or put `--parts-dir PATH` before the command to read another trusted directory of generated part folders. Alternate directories skip the disk cache. Interpret the `parts/` prefix as that directory.
- On an empty catalogue check the root and generated YAML IDs. If a new tool fails registration, check the reported folder and its docstring. Use `GET /health` and `catalog_summary` for counts.
- To test, install pytest with `& $py -m pip install "pytest>=8,<10"` and run `& $py -m pytest -q mcp_server/tests`. The suite uses temporary parts and a temporary loopback port.
