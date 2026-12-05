# Add one queued OOMP part

Work from the root of `oomp_electronic_version_5`. Your deliverable is one new `config/zcode_part_details/<oomp-id>/working.yaml`. The catalogue's Make All job discovers this file automatically. Use the create-only command below. Leave generated output, the queue, existing parts and family Python files to the maintainer.

## 1. Identify the part

Read the assigned rank in [the queue](../../queue/recommended_parts_ranked.md). Search the full order code, its normalised spelling and any supplier code in `config/zcode_part_details`, `parts` and the appropriate `working_oomp_populate_<family>*.py` files. If the same variant exists, return its path and stop. For a generic passive, match the value, package, tolerance and rating that distinguish the queued item.

**Next trial — rank 2, Diodes Incorporated DMG2305UX-7.** Search for `DMG2305UX` and `dmg2305ux_7`. In `working_oomp_populate_transistor.py`, find `si2301cds_t1_ge3` for the SOT-23 P-channel MOSFET taxonomy. Verify the new device's ratings and numbered gate, source and drain from its own PDF. The queue estimates 37 positions across 24 projects. Record a board match only if you inspect the board.

## 2. Find the evidence

1. Search DigiKey or Mouser for the exact MPN. Open the matching listing and follow its **Datasheet** link. One verified copy is enough. If unavailable, try the other distributor or the manufacturer.
2. Check the manufacturer, ordering suffix, package, and the relevant table column. Record the listing URL, direct PDF URL, document number, revision and page numbers. Copy supplier SKUs exactly, including packaging suffixes.
3. Read the package drawing. Record general dimensions in millimetres. Name basic, nominal or maximum values explicitly. In `drawing_handoff`, record the drawing number and view, pitch, terminal geometry, pin-1 or polarity cue, tolerances and specific unknowns. Keep the lead span distinct from the body width. A land pattern describes PCB copper.
4. If present, match a KiCad library symbol and footprint to the documented pin functions, pad numbering, pitch and package envelope. Preserve their exact library IDs. A verified existing model may be used. If unavailable, record the missing evidence and continue with dimensions. The later modelling agent owns drawing and geometry creation.

## 3. Write one YAML mapping

Use the [completed MCP73831T-2ACI/OT definition](electronic_ic_power_management_battery_charger_ic_sot_23_5_microchip_mcp73831t_2aci_ot/working.yaml) to see the format. Pick the **taxonomy** from a nearby part of the **new part's family**. An IC uses levels 3/4/5 for function/subtype/package. Other families have their own level order. Quote all taxonomy strings, particularly `"0603"`. Level 14 is the manufacturer and 15 the normalised MPN when the family uses them. Keep the printed MPN in `part_number_manufacturer`.

| Field | What goes here |
| --- | --- |
| `taxonomy_2`, other applicable `taxonomy_N` | Family and identity tokens in catalogue order. Level 1 defaults to electronic. |
| `product_url`, `datasheet_url`, `datasheet_note` | Exact listing, direct document, revision and pages. Keep references in YAML for this single-file workflow. |
| `pins` | For numbered terminals use `pin_1: {number: "1", name: "G", type: "input"}` and continue with the actual pinout. For arrays record verified pairs. For unpolarised two-terminal parts, avoid inventing polarity. |
| `dimensions_mm`, `drawing_handoff` | Positive numeric dimensions, plus a mapping of named text notes. State which values remain unknown. |
| Purchasing | Optional `part_number_digikey`, `part_number_mouser`, `part_number_lcsc`, `part_number_jlcpcb`, and `procurement_notes` for ratings or variant details. |
| `kicad`, optional `kicad_step` | Verified `symbol` and `machine_solder` IDs, plus `hand_solder` only if verified. To preserve a library STEP when local libraries are absent, supply the official versioned KiCad model URL and the SHA-256 of its downloaded bytes, as in the example. Omit unavailable fields. |

## 4. Add and check

In PowerShell, replace the placeholder with the complete YAML. The command validates it, derives the canonical folder and refuses an existing ID. It creates one source file. A failed validation prints the problem. Correct the proposed YAML and retry. On a duplicate, inspect the existing definition and stop.

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
@'
<complete YAML mapping here>
'@ | python -B zcode_part_details.py add
```

Copy the folder name from the printed path. Run these two read-only checks.

```powershell
$partId = '<printed folder name>'
python -B action_generate.py --filter $partId --exact --check
git status --short --untracked-files=all -- "config/zcode_part_details/$partId"
```

Return the path, the validation result, the PDF revision and the page supporting the pinout or other distinguishing specification. Report remaining CAD or board-match questions. Stop after this part. The maintainer runs `python action_make_all.py`; for a one-part preview they can use `python action_generate.py --filter $partId --exact`.
