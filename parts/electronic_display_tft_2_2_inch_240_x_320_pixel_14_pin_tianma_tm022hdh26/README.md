# Tianma TM022HDH26 2.2 inch 240 &#x00D7; 320 SPI TFT LCD with ILI9340C and 14-way flex

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/display/tft/2_2_inch/240_x_320_pixel/14_pin/tianma/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`4VGLUY`** or the three words **language excess month**.






## Drawing and model handoff

- **assembly** — Assembly hold. Verify the exact panel revision, exposed tail face, bend radius and alignment before soldering. Trial-fit the three &#x00D8;1 &#x00B1;0.10 pegs against the four &#x00D8;1 host holes and check adhesive thickness. Confirm the current in each LED over supply and temperature, SPI timing, reset and logic levels. Keep 5 V off VCC and logic pins.
- **board evidence** — Adafruit PiTFT 2.2 inch HAT U2 R90, DISP_LCD_TM022HDH26. Pins 1/8 ground, 2 TFT_RST pulled up by R6 (10 k&#x03A9;) with supervisor IC1, 3 SPI_SCLK, 4 TFT_DC, 5 SPI_CE0, 6 SPI_MOSI, 7 SPI_MISO, 9 at 3.3 V. Pin 10 at 5 V is the backlight anode only. Pins 11&#x2013;14 have separate 100 &#x03A9; resistors R4/R5/R8/R7 respectively to the collector of low-side Q1 MMBT2222.
- **dimensions** — Panel 40.10 &#x00D7; 55.20 &#x00D7; 2.35 excluding double-sided tape. Three rear pegs project 1.20. Display envelope 40.10 &#x00D7; 75.20 &#x00D7; 3.55 with 20.00 unfolded flex extension. Active area starts 3.13 from left and 2.96 from top.
- **land pattern** — Host pattern only, matching original U2. Fourteen 0.50 &#x00D7; 3.00 mm lands without paste at 0.80 pitch. KiCad local pin 1 at (-5.20,11.184), pin 14 at (5.20,11.184). &#x00D8;1 NPTH pair at (&#x00B1;6.65,11.534) and four &#x00D8;1 holes on 37 &#x00D7; 46.5 centres. Tianma p. 20 shows 13.30 and 10.40 spans, three rear pegs and no recommended PCB artwork. The printed pitch formula is inconsistent. Fourteen contacts give thirteen 0.80 intervals. Confirm fit and solder process.
- **marking** — No readable fixed legend established. Omit drawing annotations, temporary film, serial and production text. Screen illustrated off.
- **model reference** — Based on p. 20, viewing face up and flex extended. Simplified rear features, tape, plating, inactive glass, frame, stack and flex openings. Finger width and finish illustrative. Includes three locating pegs. No adhesive or removable film in the envelope. Display only.
- **orientation** — Viewing face up with the unfolded tail below. Pin 1 leftmost and pin 14 rightmost. The rear view reverses the sequence. PCB lands represent the folded placement.
- **package reference** — TM022HDH26-00 p. 20. 2.2 inch portrait module with integral solder flex. Viewing direction 6 o&#x2019;clock.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Shanghai Tianma Micro-Electronics |
| OOMP ID | `electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26` |
| Type | Display |
| Package / style | tft |
| Outline | 40.1 &#x00D7; 75.2 mm |
| Documented pins | 14 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Backlight | Common anode 10, four separate cathodes 11&#x2013;14. At 25 &#x00B0;C each LED is typically 15 mA at 3.2 V, absolute maximum 25 mA per LED. Limit each branch separately. Four at nominal current total 60 mA. |
| Driver | ILI9340C, four-wire SPI, 8-bit serial transactions. 65K or 262K colours, no touch panel. |
| Operating temperature | &#x2212;20 to +70 &#x00B0;C |
| Supply voltage | Pin 9 feeds both rails. Use the overlap 2.3&#x2013;3.3 V, 2.8 V typical. Logic alone is listed as 1.65&#x2013;3.3 V and analog as 2.3&#x2013;3.3 V. VIH &#x2265;0.7 VCC, VIL &#x2264;0.3 VCC. |
| Timing | At 25 &#x00B0;C, write clock period &#x2265;100 ns and read &#x2265;150 ns. RESET low &#x2265;10 &#x00B5;s. See pp. 12&#x2013;14 for reset recovery and power sequencing. Enable the backlight after display on. |





## Engineering drawings


[![Tianma TM022HDH26 2.2 inch 240 &#x00D7; 320 SPI TFT LCD with ILI9340C and 14-way flex A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Front pad map](data/drawings/pad_map.svg) · [Pad coordinates](data/drawings/pads.csv) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.












## General dimensions

| Measurement | Value |
| --- | ---: |
| Active Height | 45.12 mm |
| Active Width | 33.84 mm |
| Flex Alignment Pitch | 13.3 mm |
| Flex Extension | 20.0 mm |
| Flex Tip Width | 15.9 mm |
| Height | 3.55 mm |
| Lead Pitch | 0.8 mm |
| Length | 40.1 mm |
| Panel Height | 55.2 mm |
| Panel Thickness | 2.35 mm |
| Panel Width | 40.1 mm |
| Pixel Pitch | 0.141 mm |
| Rear Peg Projection | 1.2 mm |
| Viewing Height | 46.12 mm |
| Viewing Width | 34.84 mm |
| Width | 75.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `TM022HDH26` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | GND | power_in |
| 2 | RESET | input |
| 3 | SCL | input |
| 4 | D/CX | input |
| 5 | CS | input |
| 6 | SDI | input |
| 7 | SDO | output |
| 8 | GND | power_in |
| 9 | VCC | power_in |
| 10 | LEDA | passive |
| 11 | LEDK1 | passive |
| 12 | LEDK2 | passive |
| 13 | LEDK3 | passive |
| 14 | LEDK4 | passive |




## Datasheet

[View the datasheet](data/datasheet.pdf) · [Product listing](https://datasheet4u.com/datasheets/Tianma/TM022HDH26/855551)



Shanghai Tianma Micro-Electronics TM022HDH26 preliminary specification V1.0, 21 February 2011 via Datasheet4U. Specifications p. 4, terminals p. 5, ratings pp. 6&#x2013;7, timing pp. 9&#x2013;14. Mechanical drawing TM022HDH26-00 p. 20. Cover and Adafruit identify TM022HDH26. Confirm the fitted revision.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `display` |
| 3 | `tft` |
| 4 | `2_2_inch` |
| 5 | `240_x_320_pixel` |
| 6 | `14_pin` |
| 14 | `tianma` |
| 15 | `tm022hdh26` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Pinout drawing**<br>Pin layout or front pad numbers. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **Square schematic**<br>Compact electrical symbol. | <img src="data/working_svg_square_schematic_300.png" alt="Square schematic" width="160"> | [SVG](data/working_svg_square_schematic.svg) · [PNG](data/working_svg_square_schematic.png) · [Preview](data/working_svg_square_schematic_300.png) |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **KiCad symbol library** | — | [KICAD_SYM](data/kicad/electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26.kicad_sym) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **KiCad symbol, unit 1** | <img src="data/kicad/kicad_symbol_unit_1.png" alt="KiCad symbol, unit 1" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1.svg) · [PNG](data/kicad/kicad_symbol_unit_1.png) |
| **KiCad symbol, unit 1 (square view)** | <img src="data/kicad/kicad_symbol_unit_1_square.png" alt="KiCad symbol, unit 1 (square view)" width="160"> | [SVG](data/kicad/kicad_symbol_unit_1_square.svg) · [PNG](data/kicad/kicad_symbol_unit_1_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **PCB pad numbers** | <img src="data/drawings/pad_map_300.png" alt="PCB pad numbers" width="160"> | [SVG](data/drawings/pad_map.svg) · [PNG](data/drawings/pad_map.png) · [Preview](data/drawings/pad_map_300.png) |
| **KiCad footprint coordinates in mm** | — | [CSV](data/drawings/pads.csv) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Front PCB placement** | <img src="data/drawings/placement_300.png" alt="Front PCB placement" width="160"> | [SVG](data/drawings/placement.svg) · [PNG](data/drawings/placement.png) · [Preview](data/drawings/placement_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_display_tft_2_2_inch_240_x_320_pixel_14_pin_tianma_tm022hdh26)



[Browse this category](../../navigation/electronic/display/tft/2_2_inch/240_x_320_pixel/14_pin/tianma/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).