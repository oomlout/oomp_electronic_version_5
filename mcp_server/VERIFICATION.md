# OOMP server verification

Windows, Python 3.12.0, Flask 3.1.3 and the official MCP Python SDK 2.4.0. Checked on 22 December 2026. Counts describe the generated catalogue at the time of the run.

## Automated checks

From the checkout root, using the isolated environment described in the [human guide](README.md), both commands succeeded.

```powershell
.\mcp_server\.venv\Scripts\python.exe -m pip check
.\mcp_server\.venv\Scripts\python.exe -m pytest -q mcp_server/tests --tb=short
```

All 27 tests passed in 22.18 seconds, including the LAN address check. Dependency checking reported no broken requirements.

- [Tool and discovery tests](tests/test_tools.py) cover canonical and alternate identities, collisions, no matches, omitted history fields, paging, category filters, KiCad reference searches, pins, argument limits, invalid manifests, path escapes, missing files, cache refresh and a new folder discovered without shared edits.
- [Transport tests](tests/test_transports.py) run the CLI, module stdio subprocess, absolute-path desktop launcher from a different directory and a separate HTTP process on a temporary loopback port. The official client discovers tools, calls them, reads resources and requests the prompt. Flask checks cover browser HTML, guides, schemas, success and error bodies, Host and Origin rejection.
- [Service tests](tests/test_services.py) cover unit prefixes and ranges, unknowns and conflicts, comparisons, BOM validation, CSV fidelity and formula escaping, altered exports, source revisions, missing KiCad installations, evidence restrictions, project usage and incremental snapshot replacement.
- Real SDK listeners on both transports received catalogue and component updates. The stdio test changed a temporary record and waited for automatic refresh. The HTTP test invoked refresh_catalog after the change. Both verified the new content. The production parts were left untouched.

## Release 2 live checks

| Check | Observed |
| --- | --- |
| Running service | 3,208 components, zero invalid records, 16 tools, two static resources, three templates and one prompt. The official client connected to the host's Wi-Fi IPv4 address on port 8899. No separate client machine was used. |
| Selection | Package 1206, 10k and ..1% returned electronic_resistor_1206_10000_ohm. Comparing C17902 and C1489 returned tolerances of 1% and 5%. |
| BOM and browser | A two-line batch preserved a missing part in JSON and CSV. Headless Chrome checked the CSV download link, comparison rows and four MCU drawing links without console errors. |
| KiCad | The 2LLNC machine-solder export matched 32 unique pins and 32 numbered pads, recorded catalogue numbers and both file hashes. Both installed source hashes matched using KiCad 10.99.0. The hand-solder variant was absent. |
| Resources and usage | Read the 78,056-byte 2LLNC symbol PNG and a 1,131,214-byte local capacitor PDF via MCP. The project index returned two records for 2LLNC. |
| Rescan | An unchanged live catalogue returned zero added, removed or updated entries. |

The full machine-solder check recorded 2,510 matches and 698 records for review. The review set included 421 needs_review manifests, 125 not_applicable, 34 partial_approved and 118 complete manifests. The 118 included extra pad numbers, source discrepancies, differences with recorded pins and 25 exports without numbered pins or pads. These categories overlap. An MP pad can be a mounting point. A mechanical part can legitimately have no pin numbers. Investigate each result before drawing conclusions about a design. The local run saved the review set in `mcp_server/.cache/kicad_machine_solder_review.csv`. It is a snapshot and is excluded from version control.

## Release 1 baseline

| Check | Observed |
| --- | --- |
| Health | 3,208 components, zero invalid records and seven tools on port 8899. |
| Network access | Confirmed the listener on 0.0.0.0 port 8899. From the server machine, localhost, 127.0.0.1 and its Wi-Fi IPv4 address each served the browser page, health, JSON API and an MCP component lookup without credentials. Access through the firewall from another device remains untested. |
| Index | The first scan took about 101 seconds. After the legacy-code change a fresh build took about 46 seconds and a warm load took 1.7 seconds. These timings exclude interpreter and SDK startup. |
| Real MCP calls | The Python client passed the same lookups on Streamable HTTP and the desktop stdio launcher. C14877, 2LLNC, dress bitter caught and ATmega328P-AU identified the same MCU. Pin 1 was PD3. Both reverse searches returned that component. The resource and review prompt loaded. |
| Resistor | Legacy 2O27T and current 2O27TX resolved to electronic_resistor_1206_10000_ohm with LCSC C17902. Searching 10000 ohm 1206 returned the two 10 kΩ records, excluding higher values with the same digit prefix. |
| KiCad | The MCU had an existing symbol and machine-solder footprint and a missing hand-solder warning. The TI NE555DR record reported needs_review. |
| All current manifests | 2,588 complete, 509 needs_review and 111 not_applicable. Existence checks found 2,605 symbols, 2,655 machine-solder and 1,880 hand-solder exports. No unrecognized manifest entries were reported. |
| Browser | Headless Chrome via Selenium used the live form to search C14877, read the MCU pinout and inspect its assets. The last run had no browser console errors. |

The original baseline covered catalogue access and the format of the KiCad handoff. The follow-up checks above include local library hashes. Electrical correctness still requires manual review. Review the manifest and manufacturer datasheet before design use.
