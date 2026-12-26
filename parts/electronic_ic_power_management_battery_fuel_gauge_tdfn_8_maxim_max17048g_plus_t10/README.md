# Maxim MAX17048G+T10 single-cell lithium-ion fuel gauge

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/power_management/battery_fuel_gauge/tdfn_8/maxim/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`1O5HM`** or the three words **client north omit**.






## Drawing and model handoff

- **dimensions** — 2.00 &#x00B1;0.10 mm square, height 0.75 &#x00B1;0.05 mm. Pitch 0.50 mm. D2 = 0.80 and E2 = 1.20 mm, each &#x00B1;0.10 mm.
- **land pattern** — 0.775 &#x00D7; 0.25 mm edge lands. EP 0.80 &#x00D7; 1.20 mm after rotating the drawing. Ten DFN-8 and five TDFN layouts checked have longer 1.38 mm board lands. No automatic alias.
- **model reference** — KiCad TDFN-8-1EP references Maxim 21-0168.
- **open questions** — No exact installed MAX17048 symbol found. Verify land drawing 90-0065 separately before manufacturing.
- **orientation** — KiCad rotates the row of pads to the left. Pin 1 at upper left. Centre pad 9 is EP, tied to GND. CTG connects to ground. Connect CELL and VDD to cell positive even though CELL is internally disconnected on MAX17048. Ground QSTRT if unused.
- **package reference** — 8 TDFN-EP T822+3. Use the 8-lead drawing, not WLP.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Maxim Integrated |
| OOMP ID | `electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10` |
| Type | IC |
| Package / style | tdfn 8 |
| Length &#x00D7; width | 2 &#x00D7; 2 mm |
| Documented pins | 9 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Function | Single-cell lithium-ion fuel gauge |
| Interface | I&#x00B2;C |
| Operating temperature | &#x2212;40 to +85 &#x00B0;C |
| Supply voltage | 2.5 to 4.5 V |








## Purchasing notes

G+T10 is the orderable tape-and-reel TDFN. Do not infer an exact order from a /T label. MAX17049 is a separate two-cell device.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Exposed Pad X | 0.8 mm |
| Exposed Pad Y | 1.2 mm |
| Height | 0.75 mm |
| Lead Pitch | 0.5 mm |
| Length | 2 mm |
| Maximum Height | 0.8 mm |
| Width | 2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `MAX17048G+T10` |
| JLCPCB | [`C2682616`](https://jlcpcb.com/partdetail/C2682616) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | CTG | power_in |
| 2 | CELL | passive |
| 3 | VDD | power_in |
| 4 | GND | power_in |
| 5 | ALRT | open_collector |
| 6 | QSTRT | input |
| 7 | SCL | input |
| 8 | SDA | bidirectional |
| 9 | EP | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



Maxim 19-6171 Rev 7, November 2016. Pin functions p. 6. Page 18 names MAX17048G+T10, T822+3 and outline 21-0168. Separate Maxim drawing 21-0168 Rev M pp. 1&#x2013;2, row T822-3, applies to + packages. https://www.analog.com/media/en/package-pcb-resources/package/pkg_pdf/tdfn/21-0168.pdf





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `power_management` |
| 4 | `battery_fuel_gauge` |
| 5 | `tdfn_8` |
| 14 | `maxim` |
| 15 | `max17048g_plus_t10` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad asset licence** | — | [MD](data/kicad/LICENSE.md) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad symbol and footprint overview** | <img src="data/kicad/contact_sheet.png" alt="KiCad symbol and footprint overview" width="160"> | [PNG](data/kicad/contact_sheet.png) |
| **Hand-solder footprint guide** | — | [MD](data/kicad/hand_solder/README.md) |
| **Machine-solder footprint drawing** | <img src="data/kicad/kicad_footprint_machine_solder.png" alt="Machine-solder footprint drawing" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder.svg) · [PNG](data/kicad/kicad_footprint_machine_solder.png) |
| **Machine-solder footprint (without silkscreen)** | <img src="data/kicad/kicad_footprint_machine_solder_bare.png" alt="Machine-solder footprint (without silkscreen)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare.png) |
| **Machine-solder footprint (without silkscreen, square view)** | <img src="data/kicad/kicad_footprint_machine_solder_bare_square.png" alt="Machine-solder footprint (without silkscreen, square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_bare_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_bare_square.png) |
| **Machine-solder footprint (square view)** | <img src="data/kicad/kicad_footprint_machine_solder_square.png" alt="Machine-solder footprint (square view)" width="160"> | [SVG](data/kicad/kicad_footprint_machine_solder_square.svg) · [PNG](data/kicad/kicad_footprint_machine_solder_square.png) |
| **Machine-solder footprint guide** | — | [MD](data/kicad/machine_solder/README.md) |
| **Machine-solder footprint** | — | [KICAD_MOD](data/kicad/machine_solder/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10.kicad_mod) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Render inputs** | — | [JSON](data/kicad/render_inputs.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10)



[Browse this category](../../navigation/electronic/ic/power_management/battery_fuel_gauge/tdfn_8/maxim/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).