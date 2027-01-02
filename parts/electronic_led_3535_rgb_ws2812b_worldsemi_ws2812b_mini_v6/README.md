# Worldsemi WS2812B-Mini-V6 intelligent control RGB LED

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/led/3535/rgb/ws2812b/worldsemi/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3EXTRR`** or the three words **fiscal combine trash**.



![Worldsemi WS2812B-Mini-V6 intelligent control RGB LED provisional KiCad model](data/intake_render/mat.png)

Provisional illustration from the selected KiCad model. The text is a scene label, not a verified package marking. [Studio close-up](data/intake_render/render.png) · [Open Blender scene](data/intake_render/scene.blend) · [Render provenance](data/intake_render/manifest.json)




## Drawing and model handoff

- **appearance** — The exact-SKU LCSC reference photo shows a colourless optical window and no legible top code. The blue aperture in the studio and mat images comes from the provisional KiCad model.
- **board evidence** — The audit identifies 83 references on 17 projects. Individual board footprints were not inspected here; some boards may use SK6812MINI variants with different pin mapping - see queue entry for Feather RP2040 comparison.
- **dimensions** — The drawing labels one body direction 3.46 &#x00B1;0.5 mm and lens diameter 2.85 &#x00B1;0.03 mm. Height is 1.9 mm with +0/-0.1 mm tolerance. The other body direction is not dimensioned in the pictured view.
- **model reference** — The reflow footprint adapts KiCad LED_SMD:LED_WS2812B-Mini_PLCC4_3.5x3.5mm to the V1.3 drawing, retaining its pin positions by quadrant and its pin-3 orientation cue. Symbol LED:WS2812B matches all four pin functions. The KiCad STEP and fabrication outline remain provisional package illustrations.
- **open questions** — The second body axis is unspecified in the mechanical drawing. The exact package marking and geometry still need verification. Each target board needs a variant check. The Feather RP2040's identified OPSCO SK6812MINI-B-012 uses a different pin map.
- **orientation** — Pin configuration on page 2 shows VDD at pin 1 (left-top), DIN at pin 4 (right-top), VSS at pin 3 (right-bottom), DOUT at pin 2 (left-bottom). The recommended pad diagram numbers the same positions. The triangular cut corner is at the pin-3 position in the manufacturer view.
- **package reference** — Worldsemi WS2812B-Mini-V6 datasheet V1.3, page 2 mechanical dimensions and pin configuration views.
- **terminals** — Four SMD pads at package corners. The reflow footprint uses the recommended oval 1.80 x 1.00 mm lands on 3.13 mm horizontal and 1.78 mm vertical centres. The 3.50 x 3.50 mm nominal outline in that diagram is a board layout reference.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Worldsemi |
| OOMP ID | `electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6` |
| Type | LED |
| Package / style | 3535 |
| Documented pins | 4 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Operating temperature | -40 to +85 &#x00B0;C |
| Oscillator frequency | 800 kHz typical |
| Quiescent current | 1 &#x00B5;A maximum at VDD = 5 V, RGB off |
| Supply voltage absolute maximum table | +3.3 to +5.3 V |





## Engineering drawings

[All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Maximum Height | 1.9 mm |
| Width | 3.46 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `WS2812B-Mini-V6` |
| LCSC | [`C52941386`](https://www.lcsc.com/product-detail/C52941386.html) |
| JLCPCB | [`C52941386`](https://jlcpcb.com/partdetail/C52941386) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | VDD | power_in |
| 2 | DOUT | output |
| 3 | VSS | power_in |
| 4 | DIN | input |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Worldsemi WS2812B-Mini-V6 Intelligent control LED datasheet V1.3, 8 pages. Page 1 covers the feature set and package overview. Page 2 gives mechanical dimensions (3.46 &#x00B1;0.5 mm in the labelled direction, height 1.9 mm maximum), pin configuration (1=VDD, 2=DOUT, 3=VSS, 4=DIN), recommended pad size (1.80 x 1.00 mm on 3.13 by 1.78 mm centres) and the pin function table. Page 3 has absolute maximum ratings (VDD +3.3 to +5.3 V, operating -40 to +85 C), electrical characteristics at 5 V, and switching timing. Page 4 gives LED brightness at 12 mA/5 V and wavelength ranges. The downloaded PDF is image-based with no extractable text. LCSC C52941386 confirms the orderable MPN matches Worldsemi WS2812B-MINI-V6, SMD3535-4P package, in stock.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `led` |
| 3 | `3535` |
| 4 | `rgb` |
| 5 | `ws2812b` |
| 6 | `worldsemi` |
| 7 | `ws2812b_mini_v6` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) · [STEP](data/kicad/kicad_footprint_machine_solder.step) |
| **Machine-solder footprint (3D view)** | <img src="data/kicad/kicad_footprint_machine_solder_3d.png" alt="Machine-solder footprint (3D view)" width="160"> | [PNG](data/kicad/kicad_footprint_machine_solder_3d.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Manifest** | — | [JSON](data/intake_render/manifest.json) |
| **Mat** | <img src="data/intake_render/mat.png" alt="Mat" width="160"> | [PNG](data/intake_render/mat.png) |
| **Mat manifest** | — | [JSON](data/intake_render/mat_manifest.json) |
| **Mat preview** | <img src="data/intake_render/mat_preview.webp" alt="Mat preview" width="160"> | [WEBP](data/intake_render/mat_preview.webp) |
| **Preview** | <img src="data/intake_render/preview.webp" alt="Preview" width="160"> | [WEBP](data/intake_render/preview.webp) |
| **Render** | <img src="data/intake_render/render.png" alt="Render" width="160"> | [PNG](data/intake_render/render.png) |
| **Scene** | — | [BLEND](data/intake_render/scene.blend) |
| **Led ws2812b-mini plcc4 3.5x3.5mm** | — | [STEP](data/kicad_models/LED_SMD.3dshapes/LED_WS2812B-Mini_PLCC4_3.5x3.5mm.step) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_led_3535_rgb_ws2812b_worldsemi_ws2812b_mini_v6)



[Browse this category](../../navigation/electronic/led/3535/rgb/ws2812b/worldsemi/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).