# OOMP component MCP implementation plan

Design baseline, 22 December 2026. [Operator guide](README.md) · [Agent guide](AI.md)

## Purpose and boundary

Give an assistant the same component identity from a search result, a CLI script and a KiCad handoff. Read generated `parts/<id>/working.yaml` as Parts Explorer does. Keep the service independent of the generator, intake queues, sibling project checkout and running KiCad. All component access is read-only. Leave Parts Explorer and its port 5703 alone.

Success means an MCP client can resolve the cover example by `2LLNC`, `dress bitter caught`, `C14877` or `ATmega328P-AU`, inspect pin 1 and obtain the exact symbol and machine footprint, with evidence about missing assets. A human should be able to repeat that locally in a browser or PowerShell. A new capability should take one new directory and a restart.

## Research and interface decisions

| Source consulted | Application here |
| --- | --- |
| [MCP server features](https://modelcontextprotocol.io/specification/2026-07-28/server/index) | Tools execute queries, resources expose addressable data, prompts give a user-invoked workflow. Publish descriptions, JSON schemas and read-only annotations. |
| [MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) and [HTTP security](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) | Use standard stdio with clean stdout, and one Streamable HTTP endpoint. Validate Origin and Host against the local socket address. Listen on all IPv4 interfaces by default for closed-network clients. |
| [Official Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Use MCPServer, native schema generation, protocol/version handling, client tests and ASGI transport lifecycle. Keep Flask for the human and JSON routes using a WSGI adapter on that same listener. |
| [mixelpixx KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server#readme) | Its search_symbols, search_footprints and search_jlcpcb_parts connect parts to design tools. Expose OOMP-scoped matches, supplier codes and exact Library:Item strings. Report installed availability only after a local master lookup. |
| [lamaalrajih kicad-mcp](https://github.com/lamaalrajih/kicad-mcp#readme) | Separate project data resources from tools and reusable prompts. Use stable OOMP URIs for catalogue data. |
| [EasyEDA Copilot](https://github.com/biosshot/easyeda-copilot#readme) | Resolve exact manufacturer numbers before design work. Preserve multiple candidates and require disambiguation. |

Interoperation is through values shared by an MCP host. No other server is launched. A KiCad client should split the first colon into library and item when needed, confirm availability through its own library tools, and check the datasheet and pin/pad mapping before any placement.

## Architecture and contracts

1. A package entry point provides `serve`, `stdio`, `list`, `read URI` and `call NAME [JSON]`. The last three work without a web process. A server operator can override the parts directory and port. Use UTF-8 and stderr diagnostics, nonzero CLI failure status and JSON results.
2. Discover trusted `functions/<snake_case_name>/working.py` in sorted order at process start. Use the folder name, typed working function, docstring and optional resource URI or prompt marker. Fail clearly for a broken plugin. Ignore private/helper directories. No central list of names, manual imports, custom route map or per-tool CLI edits. Apply the same discovery to resources and prompts. Share lookup and transport infrastructure only.
3. Project safe, relevant fields from YAML. Avoid exposing nested generation logs or reading arbitrary client paths. Key records by directory, check embedded IDs, skip invalid records with counts. Index normalized case-insensitive exact aliases and searchable tokens separately. Preserve numeric values and package distinctions. Build a compact restart cache keyed by record signature and schema version. Refresh changed and removed entries on startup, tolerate a missing or corrupt cache. Publish a consistent in-process snapshot. Check CAD files at lookup time.
4. Use one SDK registry for tool discovery and execution. Serve `/mcp` with stateless Streamable HTTP with SSE support, Flask at `/` with an interactive query form, `/health`, `/api/tools` and `POST /api/tools/<name>`. Return 400 for malformed calls and 404 for unknown functions. Cap request sizes. Avoid returning internal exception traces. The trusted network service listens on `0.0.0.0:8899` without authentication.
5. Keep a human guide with installation, use, extension and troubleshooting, and a compact AI guide with argument examples, result semantics and decision rules. Expose the AI instructions as a resource. Generate the live reference from discovery.

## Release 1 feature checklist

| Folder | Intended behavior and acceptance criteria |
| --- | --- |
| search_components | Ranked, deterministic case-insensitive terms and exact codes with category filter, bounded limit, offset, total and next offset. Return compact identity rows. |
| get_component | Resolve one ID, short code, three words, manufacturer or distributor number. Include names, taxonomy, dimensions, source, supplier details and datasheet when recorded. Report no match or ambiguous aliases without guessing. |
| get_pinout | Look up recorded pins, numeric ordering, optional exact pin number and explicit empty results. |
| get_kicad_assets | Return declared symbol and solder variants separately from current manifest status, issues and existing local files. Validate containment and identity, exclude historical copies. |
| search_symbols, search_footprints | Filter the local catalogue by library or item text and return matching KiCad references with OOMP identities. |
| catalog_summary | Counts by category, indexed records and load problems for discovery and diagnostics. |
| agent_guide, component_record | Read the compact guide and a templated component resource via MCP. |
| review_component | Provide a reusable prompt for identity, datasheet and KiCad verification. |

## Rollout and verification

1. Baseline the repository, reference servers and SDK. Write this design before changing code.
2. Isolate dependencies in a local virtual environment. Implement the reader and test against generated records and temporary fixtures. Record cold and warm behavior. Keep derived cache files out of version control.
3. Implement discovery and the release folders. Exercise aliases, collisions, paging, invalid inputs, corrupt data, missing assets, path escape attempts and a new plugin without editing any shared file.
4. Connect Flask, the CLI and both SDK transports. Run a subprocess client on stdio and a real loopback HTTP client. Check discovery, structured results, prompt and resource reads, browser/API behavior, invalid origins and error handling.
5. Verify the live checkout using the cover MCU and a resistor. Publish the two guides and a test report. Leave the closed-network service available with restart and stop instructions. Roll back by stopping the service and removing the isolated installation. No catalogue migration is required.

## Release 2 implementation and acceptance criteria

- **Selection** — unit-aware resistance, capacitance, voltage and tolerance ranges, package filters and side-by-side comparisons. Require normalized fields and tests for ambiguous engineering notation first.
- **BOM review** — bounded batch resolution of MPNs, LCSC numbers and OOMP IDs, with separate missing and ambiguous lines and CSV export. Preserve input references and quantities.
- **CAD verification** — pin-to-pad comparison, provenance and revision checks, then optional installed-library lookup via a configured KiCad tool. Keep review gates explicit.
- **Evidence and usage** — allowlisted drawing and datasheet resources with size limits, then optional project where-used links. Keep external services opt-in.
- **Operations** — incremental refresh for long-running sessions and resource change notifications. Keep access within the trusted network.

### Implementation

| Capability | Discovery folders | Checks and limits |
| --- | --- | --- |
| Numeric selection | search_parameters, compare_components | Parse case-sensitive engineering notation and taxonomy with Decimal. Exclude unknowns from requested ranges. Keep all two to eight requested columns in order. |
| BOM | resolve_bom, export_bom_csv | Share one typed line schema and resolver. Accept 1 to 100 rows, preserve order and duplicates, and escape spreadsheet formula prefixes on export. |
| KiCad | verify_kicad, lookup_kicad_library | Validate manifest, hashes and selected references. Use the repository's quoted-atom parser for exports and the generator's Masters reader for original library sources, including inherited symbols. Check deployed KiCad version locally. Report missing data and leave electrical approval to the designer. |
| Files | list_evidence, drawing, datasheet | Construct fixed filenames from resolved components. Check containment, file signature and 4 MiB cap. Expose raw content via MCP, CLI read and Flask GET /api/resource. No remote fetching. |
| Projects | where_used | Load a schema version 1 usage index up to 64 MiB, invalidate by size and timestamp, page the allowlisted project fields. |
| Operations | refresh_catalog, catalog_state | Build a new index on a worker thread, reuse unchanged projected records and replace the active snapshot atomically. Keep the old snapshot on a failed root scan. Emit SDK ResourceUpdated events on the transport loop for the catalogue and changed component IDs and short codes. |

Both long-running transports poll by default every 60 seconds. Explicit refresh uses the same serialized scanner. The process-local revision advances on changes to records or invalid IDs. The monitor can coalesce rapid changes. Subscribers must read the latest state after notification and reconnect. Each direct CLI invocation starts a separate process. The scanner tracks YAML changes and the presence of packaged OOMP footprint files. Placement references use the generated OOMP library nicknames. Upstream footprint identifiers remain internal to source checks and search matching. Data files and installed masters are checked on demand.

Keep the unauthenticated listener on the trusted network. Roll back code by stopping the process and restoring the prior server folder. Rebuild the derived cache on schema change. Board edits, parts generation, orders and live stock or price claims remain outside this service.
