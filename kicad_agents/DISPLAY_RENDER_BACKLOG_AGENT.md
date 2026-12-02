# Terra handoff for outstanding studio renders

Work in the electronics checkout. The unit of work is one existing catalogue ID, one supported package appearance and one inspected catalogue page. Start with a batch of up to five. A read-only inventory may cover the catalogue. Generation and publication take exact IDs. Keep all geometry external or procedural and transient. Preserve existing edits, the separate project repository and Git history.

Read [the studio guide](DISPLAY_RENDER_AGENT.md) for rendering and evidence conventions. Use this handoff for connectors, LEDs, diodes, crystals, switches and sensors. The resistor examples in the older Terra runbook apply to a different queue.

The pilot reference sheets show [headers, LEDs and switches](../report/studio_pilots_connectors_leds_switches.png) and [diodes, crystals and sensors](../report/studio_pilots_diodes_crystals_sensors.png). The [older connector examples](../report/connector_existing_render_examples.png) show cable housings, loose contacts, an OOBB header, a terminal block and a panel socket.

| Category | First catalogue page | Second catalogue page |
| --- | --- | --- |
| Connector | [Ckmtw, 17 contacts](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin/README.md) | [BOOMELE, 20 contacts](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin/README.md) |
| LED | [3 mm, red tint](../parts/electronic_led_3_mm_red_tint/README.md) | [5 mm, green tint](../parts/electronic_led_5_mm_green_tint/README.md) |
| Diode | [MDD HER303](../parts/electronic_diode_fast_recovery_do_201ad_mdd_microdiode_semiconductor_her303/README.md) | [MDD 1N5408](../parts/electronic_diode_rectifier_do_201ad_mdd_microdiode_semiconductor_1n5408/README.md) |
| Crystal | [YXC, 10 MHz HC-49SMD](../parts/electronic_crystal_hc_49s_smd_surface_mount_2_pin_10_mhz_20_pf_60_ohm_esr/README.md) | [YXC, 12 MHz 3225](../parts/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf_80_ohm_esr/README.md) |
| Switch | [XUNPU TS-1088-AR02016](../parts/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016/README.md) | [Omron B3FS-100xP](../parts/electronic_switch_tactile_surface_mount_omron_b3fs_100xp/README.md) |
| Sensor | [Analog Devices ADXL343](../parts/electronic_sensor_accelerometer_lga_14_analog_devices_adxl343/README.md) | [Analog Devices ADXL345](../parts/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345/README.md) |

## Start with an actual queue

From the repository root, keep the normal PowerShell profile and its existing `PYTHONPATH`. The catalogue Python must be able to import the sibling OOMP libraries. The renderer uses the isolated environment from `requirements-display-render.txt`.

```powershell
$renderPython = 'tmp/display_render_env/Scripts/python.exe'
python -c "import oomp, working_oomp"
& $renderPython -c "import cadquery, mitsuba"
python -m kicad_agents.display_render_probe --output tmp/display_render/backlog.json
```

The probe reads each missing-manifest record and its machine-solder footprint (or hand-solder when empty). It reports all model references, their transforms and the installed STEP candidates. `prepared` means an existing recipe. `legacy image` means an older image is available for comparison. `footprint STEP` means a local file exists and needs review. `research` includes parts with an empty footprint. Search the installed libraries by manufacturer series or documented package for these. Use `display_render_inventory` for integrity checks on existing publications. For an alternate installation set `OOMP_KICAD_ROOT`; `OOMP_KICAD_3DMODEL_DIR` can separately select the STEP root.

### Cover all connector families

For a connector-first assignment, begin with the prepared 21- and 22-position headers, then the two- and three-position JST PH board headers listed below. Continue by family, keeping exact-ID research holds in the batch log.

Use the [complete connector ledger](../report/connector_render_coverage.json), [family totals and construction rules](../report/connector_render_coverage.md) and [representative model checks](../report/connector_render_family_examples.md). These include every connector source ID, including prior studio work, cable-side parts and connectors without a selected footprint. Work down one construction within one taxonomy family at a time. In the JSON, `workflow` selects the physical checks and `state` selects the next action. Inspect `legacy_assets` even for a prepared or published row. For example:

```powershell
$ledger = Get-Content report/connector_render_coverage.json -Raw | ConvertFrom-Json
$ledger.parts | Where-Object { $_.family -eq 'jst_ph' -and $_.workflow -eq 'cable housing' } | Select-Object id,state,legacy_assets
```

For Harwin M20 and JST GH/PH/SH/XH housings or contacts, read the exact record's `data/model_3d_source.yaml`, existing README and drawing. Match MPN, contact gender/finish, cavity count and plugged positions. Where the older studio image already represents the correct item, report that and preserve its original provenance. A legacy PNG cannot be relabelled as a new-pipeline final. The [crimp agent](CRIMP_CONNECTOR_AGENT.md) describes the underlying source and geometry. The DC-022B has its own generator, front/rear images and keyed mechanical drawing. For OOBB headers check the populated/removed map. For terminal blocks read the [4Ucon investigation](component_records/DISPLAY_RENDER_TERMINAL_BLOCK_INVENTORY.md). For XKB 23–27 positions read the [orientation conflict](component_records/DISPLAY_RENDER_HEADER_XKB_ORIENTATION_REVIEW.md). Keep these distinct from generic pin-count variations.

For the smaller families, the model-check report identifies an installed comparison when one was found. A Hirose U.FL drawing needs a manufacturer comparison for the I-PEX catalogue row. Check actual shell and mating features for USB/audio/card sockets. For a cable assembly or cell holder lacking sufficient geometry, record the exact missing dimensions and primary source sought against that ID. Continue with another row. Never use the presence of a footprint board export as proof that the connector itself was modelled.

The existing unmarked-image reuse validator has a limited chip/LED allowlist. Connector pin counts, populated positions, entry direction, plating and cavity details can all affect the image. For a new connector studio publication, follow its reviewed renderer and validate the exact output. Leave an existing drawing-based render attached to its original source and limitations.

Refresh the counts and exercise the family checks at a checkpoint. Use scratch output while working; the checked-in reports are the handoff snapshot.

```powershell
python -m kicad_agents.display_render_connector_coverage --output tmp/display_render/connector_audit
& $renderPython -m kicad_agents.inspect_connector_examples --ledger tmp/display_render/connector_audit/connector_render_coverage.json --output tmp/display_render/connector_audit/examples.md
```

For the next board-side family, start with
`electronic_connector_jst_ph_2_mm_pitch_through_hole_vertical_2_pin_jst_b2b_ph_k_s`
and its 3-pin B3B sibling. Both exact rows have a local drawing and a selected, installed KiCad STEP.
The SH two- and three-position BM02B/BM03B-SRSS-TB rows offer the SMT vertical case.
Use the following command for an individual evidence check. Inspect the identified drawing's model table,
housing dimensions, pin count, mount, finish and the STEP colour regions before creating a recipe.

```powershell
$id = 'electronic_connector_jst_ph_2_mm_pitch_through_hole_vertical_2_pin_jst_b2b_ph_k_s'
& $renderPython -m kicad_agents.inspect_connector_examples --ledger report/connector_render_coverage.json --part $id --output tmp/display_render/connector_candidate.md
```

**LED batch.** The following six generic tinted radial LEDs have individually checked records, STEP hashes, bounds and face palettes. Choose up to five that still lack a studio manifest. The two published examples are 3 mm red and 5 mm green.

| Diameter | Additional colours | ID pattern |
| --- | --- | --- |
| 3 mm | Green, blue, yellow | `electronic_led_3_mm_<colour>_tint` |
| 5 mm | Red, blue, yellow | `electronic_led_5_mm_<colour>_tint` |

**Prepared connector, diode and crystal batches.** Probe for prepared 21- and 22-position headers (HDGC and Ckmtw), MDD FR307, HER307 or 1N5404, and YXC 16 or 25 MHz 3225 crystals. Read the exact evidence file named by each recipe. Some already have scratch previews or finals. Inspect and verify those before spending time rendering again. For new switch research the installed library has PTS810 and Alps SKRK models. For new sensor research check each ST package outline and the features visible on top before selecting geometry.

## Make one part

Three research leads illustrate how to work beyond prepared recipes.

* **ST LIS3DHTR.** The source drawing notes 5/3/5/3 contacts on a 3 mm square LGA. Both installed LGA-16 3 × 3 mm models measure 1.025 mm high, but they have different pad arrangements. Inspect the footprint and underside of `LGA-16_3x3mm_P0.5mm_LayoutBorder3x5y.step` (SHA begins `32ea0fdb`), verify the pin-one corner and compare the height with the ST drawing before staging a recipe. [ST LIS3DH, package information](https://www.st.com/resource/en/datasheet/lis3dh.pdf)
* **C&K PTS810.** The catalogue gives a generic 6 × 6 mm outline. The installed `SW_SPST_PTS810.step` measures 4.6 × 3.2 × 2.5 mm overall. The manufacturer describes a 4.2 × 3.2 mm footprint and colour-coded actuators. Compare the terminal style and exact plunger on the model to a specific member of the series; document the example and the source discrepancy. [Littelfuse PTS810 ordering table and drawing](https://www.littelfuse.com/assetdocs/littelfuse-ck-tactile-pts810-series-datasheet?assetguid=f1e4bc97-66e9-4beb-99c6-eaef0bd3bff4)
* **Vishay TCRT5000L.** KiCad supplies `Vishay_TCRT5000.step`. The manufacturer's ordering table specifies 3.5 mm leads on TCRT5000 and 15 mm on TCRT5000L. Inspect the two optical elements and lead geometry. A lead-length correction should affect only the leads. [Vishay TCRT5000/L, pp. 1, 4–5](https://www.vishay.com/docs/83760/tcrt5000.pdf)

This example works for the six additional radial LEDs. Declare the exact ID and use a new scratch directory for a changed recipe. `--add` checks the source again and refuses to replace a different recipe. Stage serially.

```powershell
$id = 'electronic_led_3_mm_green_tint'
$job = "tmp/display_render/backlog/$id"
$env:OOMP_RENDER_BACKEND = 'scalar'
python -m kicad_agents.display_render_package_pilots $id
python -m kicad_agents.display_render_package_pilots $id --add
& $renderPython -m kicad_agents.display_render $id --check
& $renderPython -m kicad_agents.display_render $id --pixels 600 --samples 24 --output "$job/preview"
```

Open the preview PNG. Check shape, contact count, polarity or pin one, highlights, orientation, lettering and framing. Open the evidence and manifest alongside it. For the radial LED confirm a tinted, unpowered lens, two distinct leads and a visible flange. The Windows LLVM backend failed its tinted-lens preview on this host. The scalar backend completed the pilots. Keep the studio settings and output quality when switching backends.

```powershell
& $renderPython -m kicad_agents.display_render $id --output "$job/final"
python -m kicad_agents.publish_reviewed_display $id "$job/final"
```

Open the actual final PNG. Verify the rendered materials and inscription at full resolution. Then publish and check the README on disk. The publisher checks the exact source again, full-resolution settings, model, bounds, marking, evidence, hashes and images. It refuses a conflicting installed render. Repeating the command with the identical bundle can finish page generation after interruption.

```powershell
python -m kicad_agents.publish_reviewed_display $id "$job/final" --publish
```

For a **previously staged single-part queue**, find its exact ID in `kicad_agents/display_render_*_queue.py` and run the queue without `--add` first. Read its `prepare` function. If it has a companion render adapter, use that module for preview and final. It can supply gold contacts, generated geometry, case orientation or metallic lettering. Calling the plain renderer can lose these features. Example for a prepared header:

```powershell
$id = 'electronic_connector_header_2_54_mm_pitch_through_hole_21_pin'
$job = "tmp/display_render/backlog/$id"
$queue = 'display_render_hdgc_header_21p_queue'
python -m "kicad_agents.$queue"
& $renderPython -m kicad_agents.display_render_hdgc_header_21p --output "$job/preview" --pixels 600 --samples 24
# Inspect preview, then render the final to a fresh directory.
& $renderPython -m kicad_agents.display_render_hdgc_header_21p --output "$job/final"
python -m kicad_agents.publish_reviewed_display $id "$job/final" --queue $queue
# Inspect the final PNG and confirm the gold-coloured termination material.
python -m kicad_agents.publish_reviewed_display $id "$job/final" --queue $queue --publish
```

For a single-part queue that uses the base renderer, supply the exact ID to `display_render` and the queue name to the validator. Reuse/composite workflows have their own validators. Run the documented route when a recipe requires one. Avoid re-rendering the two review sheets' parts.

## Decide what the model can represent

| Category | Check before staging | Hold or qualify |
| --- | --- | --- |
| Connector | Compare pin count, rows, pitch, mounting, mating direction, keying, tail and body dimensions. Compare the selected manufacturer and MPN against the drawing title. | The 17p Ckmtw and 20p BOOMELE pages distinguish evidenced construction and illustrative finish. A nearby header length cannot establish plating. XKB 23–27p have an orientation conflict and an unrelated family PDF. Crimp cavities and bare contacts need different geometry. |
| LED | Check nominal diameter versus flange, lead count, lens treatment, and top/side/bottom emission. Read individual STEP face colours. | Emission colour alone leaves unlit lens colour open. Clear, diffused, tinted, infrared and RGB need separate review. The LED pilots omit internal die and bond wire. No copied lens finish across treatments. |
| Diode | Verify exact manufacturer code or family marking table, package, leads and cathode band. Check the stripe on the image. | HER303 and 1N5408 use a DO-201AD model with bent leads. 1N5408 is supported by a family sheet stored with 1N5401. A blank code table supports only a qualified illustrative label. Bridge rectifiers require their own terminal and polarity layout. |
| Crystal | Verify can or SMD body, lead/pad count, outline, height, frequency and units. Distinguish lid, skirt and insulating base materials. | The two pilots use a drawing-based HC-49SMD and a KiCad 3225 whose individual underside pads are omitted. Frequency lettering is illustrative unless a marking table identifies it. Check that 32.768 kHz has not become MHz. |
| Switch | Identify tactile, DIP, slide or encoder; mount, number of terminals and positions, raised/recessed actuator, cap height and rest state. Distinguish body width from terminal span. | XUNPU 020 is 2 mm high. Omron B3FS-100xP has force-dependent plunger colours; the pilot selects the black 1000P example. For DIP switches verify actuator shape, legends, suffix, body and mounting height. |
| Sensor | Read the exact case drawing, terminal layout, pin one, body and height. Inspect any window, port, antenna, optical pair or mesh specific to its function. | The two Analog Devices parts independently specify CC-14-1. Their generic LGA uses a documented Z scale and illustrative product text. An unverified port or an antenna under a plain LGA body needs further research. |

When a queue does not exist, record the exact source ID/MPN, document and page, local PDF hash if available, model path/hash/credit, measured bounds and face-to-material interpretation. Run `python -m kicad_agents.inspect_display_model <relative-step-path>` with the render environment. Compare package dimensions with the appropriate body or envelope. Check every transform if the footprint contains multiple models. Use an explicitly qualified family illustration only where the fit and all functionally important features are supported. Keep verified physical markings, illustrative lettering and intentionally blank packages distinct in the recipe and README. Record the missing fact and continue to another candidate if the appearance cannot be defended.

## Finish a batch

Check the exact part's source metadata, generated working YAML, README image and provenance links, web manifest, PNG and WebP. Make a labelled contact sheet from published files with `python -m kicad_agents.display_render_contact_sheet --part <id> "Short label" --part <id> "Short label" --columns 2 --output <sheet.png>`. Report published IDs, evidence limitations, test results and the next unresolved candidates. A prepared recipe, scratch final or legacy image alone is still pending publication.
