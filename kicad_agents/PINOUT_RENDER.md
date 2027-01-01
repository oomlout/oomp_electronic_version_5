# Tabletop pinout render

The main catalogue view shows the marked package on a printed sheet with
a ruled title block, numbered pin labels, an overall width dimension and a
familiar object straddling the edge of the sheet.
Show the pinout first, the mat second and the studio close-up third. If a
pinout is unavailable, lead with the mat. This illustrated
pin map complements the [engineering drawings](ENGINEERING_DRAWINGS.md).
Use manufacturer documentation to verify electrical and mechanical limits.

## Generate one part

For a full build, Make All schedules the pinout after the KiCad library
action for parts with a detailed display render. Deferred 3D jobs can run
later. Preparation-only and provisional STEP jobs do not create this view.
For an existing reviewed studio bundle, run these commands from the checkout
root using the normal repository Python. Substitute the exact ID.

```powershell
$id = 'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr'
python -m kicad_agents.mat_render_action --part $id
python -m kicad_agents.pinout_render_action --part $id
```

Use the same Blender and CAD Python setup as the mat. The host Python also
needs PyYAML, Pillow and either Segoe UI Bold and Consolas Bold or DejaVu Sans Bold
and DejaVu Sans Mono Bold. Set `OOMP_RENDER_BACKEND=scalar` to force CPU
rendering for a standalone build. The [second PC queue](../queue/project_candidates_2026_12_26/FASTER_PC_README.md)
automatically selects available GPUs. Existing current outputs are reused.
The queue can add the pinout to a published studio and mat pair without
changing either original. Use `action_render_missing.bat` for the catalogue.

Inspect `parts/<id>/data/display_render/` before refreshing the page.

| File | What to check |
| --- | --- |
| `pinout.png` | Match pin 1, polarity, numbering direction, names and package ink to the source. Check clearance between labels and leads, the width dimension, title block and reference size. |
| `pinout_preview.webp` | Check the crop and that the part and reference object remain recognizable. |
| `pinout.blend` | Open the packed scene in Blender and press F12 to render. Each Blender unit represents 1 mm. The printed sheet is a packed texture. |
| `pinout_manifest.json` | Review the orientation, pin map, dimensions, reference, marking status and input and output hashes. |

After review, refresh just this component and run the
[delivery check](DISPLAY_RENDER_TERRA_RUNBOOK.md#mat-delivery-check).

```powershell
python -m kicad_agents.publish_display_render $id
```

The README links the full image and Blender scene. The website uses the
pinout thumbnail as its first primary asset. Changes to the studio bundle, KiCad
symbol or footprint, printed identifiers, generator or outputs invalidate
the cached view.
Regenerate after changes. Save experiments in a separate copy of the scene.
When a projection is available the worker moves all four files alongside the
six studio and mat files from `C:\oomp_render\gpu_renders` into the part's
`data/display_render/` folder after validation. Page refresh remains separate.

## Six examples

Open a thumbnail to inspect the pin labels at full resolution.

| Pinout | Component | Download |
| --- | --- | --- |
| [![0201 green LED](../parts/electronic_led_0201_green_tint/data/display_render/pinout_preview.webp)](../parts/electronic_led_0201_green_tint/data/display_render/pinout.png) | 0201 green LED | [Blender scene](../parts/electronic_led_0201_green_tint/data/display_render/pinout.blend) |
| [![0805 10 kΩ resistor](../parts/electronic_resistor_0805_10000_ohm/data/display_render/pinout_preview.webp)](../parts/electronic_resistor_0805_10000_ohm/data/display_render/pinout.png) | 0805 10 kΩ resistor | [Blender scene](../parts/electronic_resistor_0805_10000_ohm/data/display_render/pinout.blend) |
| [![3 mm red LED](../parts/electronic_led_3_mm_red_tint/data/display_render/pinout_preview.webp)](../parts/electronic_led_3_mm_red_tint/data/display_render/pinout.png) | 3 mm red LED | [Blender scene](../parts/electronic_led_3_mm_red_tint/data/display_render/pinout.blend) |
| [![NE555DR timer](../parts/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr/data/display_render/pinout_preview.webp)](../parts/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr/data/display_render/pinout.png) | NE555DR timer | [Blender scene](../parts/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr/data/display_render/pinout.blend) |
| [![ATmega328P-AU](../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/display_render/pinout_preview.webp)](../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/display_render/pinout.png) | ATmega328P-AU | [Blender scene](../parts/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au/data/display_render/pinout.blend) |
| [![20-pin header](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_20_pin/data/display_render/pinout_preview.webp)](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_20_pin/data/display_render/pinout.png) | 20-pin right-angle header | [Blender scene](../parts/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_20_pin/data/display_render/pinout.blend) |

## How the scene is built

- `pinout_render_action.py` checks the studio images against the manifest
  and uses the same package preparation and marking textures as the mat.
  Keep the studio evidence and any appearance limitations. The 0805 10 kΩ
  example has a verified `1002` marking. The ATmega328P-AU example uses
  illustrative `MEGA328P` lettering. Leave unlettered LEDs unlettered.
- `pinout_sheet.py` matches pin numbers in the local KiCad symbol to
  machine-solder pad positions. A leading slash denotes active low. The
  paper scales to the package envelope, lead layout and comparison object.
  The 0201 LED faces contacts up and the radial 3 mm LED lies on its side.
  Chip resistors, chip capacitors and supported SOIC, SOP, SSOP and QFP
  variants use a top view.
- The title block uses the solid oomlout symbol on a 7 × 4 grid. Its two
  2-unit holes are centred at (2, 2) and (5, 2). Print `oom.lt/` followed
  by the six-character `md5_6_alpha` code alongside the four words from
  `bip_39_4_word_space` in the part's `working.yaml`. For older IC records
  with a shorter prefix, use OOMP's printable suffix from the full digest.
  Check the result with `oomp_labels.alpha_codes(digest)[1]`. Leave the
  hexadecimal digest off the sheet.
- The dimension shows the model's full width in the illustrated
  orientation, including leads or flanges. For instance, the nominal 3 mm
  LED has a 3.4 mm rim.
- Long single-row 2.54 mm right-angle short-tail headers rest on the back
  of the housing with the long contacts facing the camera. Match the
  left-to-right order to the pad numbers. The generic 20-pin example is
  unmarked and spans 50.8 mm.
- `pinout_blender.py` builds the plain teal work surface, paper, lights,
  camera and reference geometry in Cycles. Use AgX with Very High Contrast
  to keep the pin labels dark and the metal highlights distinct. The camera
  looks across the sheet at about 32 degrees from vertical, or 24 degrees
  for four-sided pinouts to keep the distant row legible.
- The camera spans 1.32 times the paper width. The paper texture is 4000
  pixels wide. Cycles uses a 0.91-pixel Blackman-Harris filter to preserve
  the fine print. The output width is at least 2048 pixels, or 2304 for
  more than eight pins. Inspect the full PNG to read the smallest text.
- The comparison object sits across the lower edge of the paper. For
  every span under 15 mm use the same 5 mm rice grain. Its small length
  mark is a darker shade of the grain. For larger spans use an AA cell
  measuring 50.5 mm including the terminal, with a diameter of 14.5 mm.
  Use a plain graphite sleeve with light markings and nickel terminals.
  Component and comparison object share the same millimetre scale.
  The name and length are projected onto the rice or battery itself.
  Check the lettering follows the curve and is legible in the camera view.

A reported skip leaves the two existing views available. Missing KiCad
files, missing identifiers, model transforms, mismatched pins, hidden pad
arrays and crowded layouts need review before adding support. Extend the projection in
`pinout_sheet.py` and test the pin order and physical orientation with
`python -m pytest -q kicad_agents/tests/test_pinout_render.py`. Inspect a
render against the reviewed footprint and package before using it in a batch.
