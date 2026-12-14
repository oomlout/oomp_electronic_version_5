# Texas Instruments ADS7128IRTER 8-channel 12-bit I2C ADC

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_converter/wqfn_16/texas_instruments/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`3RBEW`** or the three words **gate proof attend**.






## Drawing and model handoff

- **dimensions** — Body 2.9&#x2013;3.1 mm square, maximum height 0.8 mm; pitch 0.5 mm; exposed pad 1.68 &#x00B1;0.07 mm square.
- **marking** — TI ordering addendum PDF p. 83 lists X71X8; exact placement and variable trace fields require further evidence.
- **open questions** — Exact KiCad symbol is unavailable; candidate generic QFN footprint must be compared to TI example land pattern. No marking recipe yet.
- **package reference** — TI RTE0016C, PDF pp. 87&#x2013;88.
- **terminals** — 16 peripheral terminals plus exposed thermal pad 17, connected to ground.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| Manufacturer | Texas Instruments |
| OOMP ID | `electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter` |
| Type | IC |
| Package / style | wqfn 16 |
| Length &#x00D7; width | 3.0 &#x00D7; 3.0 mm |
| Documented pins | 17 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Analog supply | 2.35 to 5.5 V |
| Digital supply | 1.65 to 5.5 V |
| Input channels | 8 configurable analog inputs or GPIOs |
| Interface | I2C up to 3.4 MHz |
| Operating temperature | -40 to +85 &#x00B0;C |
| Resolution | 12 bits |








## Purchasing notes

IRTER: 16-pin WQFN RTE, 3000-piece large tape and reel; TI ordering addendum p. 83.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Lead Pitch | 0.5 mm |
| Length | 3.0 mm |
| Maximum Height | 0.8 mm |
| Width | 3.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `ADS7128IRTER` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | AIN2/GPIO2 | bidirectional |
| 2 | AIN3/GPIO3 | bidirectional |
| 3 | AIN4/GPIO4 | bidirectional |
| 4 | AIN5/GPIO5 | bidirectional |
| 5 | AIN6/GPIO6 | bidirectional |
| 6 | AIN7/GPIO7 | bidirectional |
| 7 | AVDD | power_in |
| 8 | DECAP | power_in |
| 9 | GND | power_in |
| 10 | DVDD | power_in |
| 11 | ADDR | input |
| 12 | ALERT | output |
| 13 | SCL | input |
| 14 | SDA | bidirectional |
| 15 | AIN0/GPIO0 | bidirectional |
| 16 | AIN1/GPIO1 | bidirectional |
| 17 | Thermal pad | power_in |




## Datasheet

[View the datasheet](data/datasheet.pdf)



TI SBAS868A, revised May 2020: pp. 1, 4&#x2013;6 give features, pin functions and ratings; PDF p. 83 ordering and marking, pp. 86&#x2013;88 package RTE0016C and example land pattern.





## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `ic` |
| 3 | `converter` |
| 4 | `analog_to_digital_converter` |
| 5 | `wqfn_16` |
| 14 | `texas_instruments` |
| 15 | `ads7128irter` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter)



[Browse this category](../../navigation/electronic/ic/converter/analog_to_digital_converter/wqfn_16/texas_instruments/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).