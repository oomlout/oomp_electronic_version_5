# Add one OOMP component

Use this file as the assignment for a part-intake agent. Your deliverable is one new folder named for the canonical OOMP ID. Write the part definition and its research notes together in `working.yaml`. If you obtain the manufacturer's PDF, save the original alongside it as `datsheet.pdf`. The publisher gives the public copy the conventional name `data/datasheet.pdf`.

## 1. Identify one part

Read the assigned row in `queue/recommended_parts_ranked.md`. Record the full order code or, for a generic passive, its value, package and applicable ratings. Search the installed catalogue, family population data, existing intake folders and supplier IDs for the exact part and plausible aliases. Report an existing match with its path. If two variants remain plausible, identify the board reference or drawing that would distinguish them.

The recommended pilot is rank 1, Microchip `MCP73831T-2ACI/OT`. The queue attributes 49 references across 49 projects to it. JLCPCB identifies the same order code as `C424093`, SOT-23-5. Microchip's DS20001984H covers multiple variants. Use Table 3-1 on page 11 for the five-lead pinout, the package drawing in section 7 for mechanical data, and page 26 for the ordering options. Match a named board symbol before attributing even one resolved project reference. The queue's links to `catalog_additions.csv` and `missing_parts.csv` did not resolve in this checkout during review. Record that gap if the original board evidence is still unavailable. [JLCPCB listing](https://jlcpcb.com/partdetail/MicrochipTech-MCP73831T_2ACIOT/C424093) · [Microchip datasheet](https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/MCP73831-Family-Data-Sheet-DS20001984H.pdf)

## 2. Choose the canonical ID

Read the taxonomy from a nearby component. The catalogue joins the nonempty levels in numeric order with underscores. For ICs, levels 3, 4, 5, 14 and 15 hold function, subtype, package, manufacturer and normalized MPN. Keep the literal ordering code, including slashes and suffixes, in `part_number_manufacturer`. The existing BQ24070RHLR row in `working_oomp_populate_ic.py` demonstrates the `power_management / battery_charger_ic` classification. Its QFN drawing and pinout belong to that TI part.

Create `config/zcode_part_details/<oomp-id>/working.yaml`. Quote taxonomy values, especially sizes such as `"0603"`. Put your findings in the new file. Shared family modules, generators and existing component folders are maintained outside the intake assignment.

## 3. Collect just the facts needed to publish and hand off

For ICs, start with the complete manufacturer order code on DigiKey or Mouser and open the listing's **Datasheet** link. Either distributor can be the best route to the manufacturer's PDF. For example, search for `"MCP73831T-2ACI/OT" DigiKey datasheet` or enter the same MPN in Mouser's catalogue. One verified copy is enough. If a link is missing or the document is ambiguous, try the other distributor or the manufacturer.

Match the manufacturer and MPN on the listing, then check the ordering table and package in the PDF. A family datasheet is usable when it covers the requested suffix and pinout. If copies differ, compare revision dates and check the manufacturer's revision history. Save the verified PDF as `datsheet.pdf`, store the direct document URL in `datasheet_url`, and use `datasheet_note` for the distributor listing URL, document number, revision and relevant pages. Keep distributor SKUs in their own purchasing fields.

Use the verified datasheet for identity, pin functions and geometry. Match the supplier's complete manufacturer order code before recording a C-number. Read the dimensioned package drawing and preserve its revision, page, drawing number and units. If identity or package is unresolved, return the specific question that blocks the addition. An unresolved 3D model can be recorded and the electrical catalogue entry can proceed.

The following is a partial YAML example for the pilot. Its canonical folder would be `electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot`. Complete the evidence before submitting it.

```yaml
taxonomy_2: "ic"
taxonomy_3: "power_management"
taxonomy_4: "battery_charger_ic"
taxonomy_5: "sot_23_5"
taxonomy_14: "microchip"
taxonomy_15: "mcp73831t_2aci_ot"
part_number_manufacturer: "MCP73831T-2ACI/OT"
part_number_jlcpcb: "C424093"
product_url: "https://jlcpcb.com/partdetail/MicrochipTech-MCP73831T_2ACIOT/C424093"
datasheet_url: "https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/MCP73831-Family-Data-Sheet-DS20001984H.pdf"
drawing_handoff:
  package_reference: "Microchip DS20001984H, section 7, five-lead SOT-23 package."
  electrical_reference: "Table 3-1, page 11. Use the SOT-23-5 column."
  open_questions: "Verify the dimensioned outline, KiCad footprint and the pin map on an affected board."
```

Extend the same YAML with the following evidence as it becomes available.

| Field | What to enter |
| --- | --- |
| `dimensions_mm` | Numeric, positive general dimensions in millimetres, e.g. keys `length`, `width`, `height`. Identify body versus overall span, nominal versus maximum, and the source in the handoff. Omit unknown values. |
| `pins` | A mapping such as `pin_1: {number: "1", name: "STAT", type: "output"}`. Transcribe every verified terminal, exposed pad and mechanical tab as applicable. |
| `kicad` | Verified installed library IDs under `symbol`, `machine_solder` or `hand_solder`. Compare package code, pitch, pad numbering and orientation with the source. Omit unverified selections. |
| `drawing_handoff` | Named text notes. Include source URLs and pages, drawing revision and view, pin-1 or polarity cue, package variant, pitch and lead span, terminal style, tolerances and mounting plane where documented. Record each unresolved measurement or orientation and where the next agent should look. Distinguish package dimensions from the recommended PCB land pattern. |
| Purchasing | Use verified `part_number_manufacturer` and applicable `part_number_lcsc`, `part_number_jlcpcb`, `part_number_digikey`, `part_number_mouser`, `part_number_farnell` or `part_number_sparkfun`. Keep variant limitations and ratings in `procurement_notes`. |

Publish general dimensions as text. Detailed drawings and original CAD belong to a later modelling assignment. For a verified footprint the publisher reads its official KiCad model references, preserves their placement and copies available library files byte-for-byte. Missing references and files are recorded in `data/intake_assets.yaml`. A package-level KiCad model does not establish manufacturer markings, colour or variant-specific dimensions.

## 4. Check and hand off

From the catalogue root, set `$partId` to the actual folder name. The first command checks the new YAML, including ownership and ID collisions, without generating catalogue files.

```powershell
python -B action_generate.py --filter $partId --exact --check
```

Return the folder path, exact supplier identity or generic specification, source pages, the check result and open modelling questions. State board-match evidence separately from the queue's estimated coverage. Stop after the assigned part.

The catalogue maintainer or publishing job runs the following after intake. Generated files belong to the publisher. It also refreshes navigation and the installable library bundle.

```powershell
python action_generate.py --filter $partId --exact
```

Inspect `parts/<id>/README.md`, `working.yaml`, `web.yaml` and `data/intake_assets.yaml`. Compare the displayed dimensions, units, pins and model references with the evidence. Open the PDF if supplied. For each available model, compare its source and published checksums. Report an unavailable model or missing board evidence explicitly.
