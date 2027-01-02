# Zio TCT40-16T ultrasonic transmitter, 10 mm lead pitch (board reference)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/sensor/ultrasonic/transmitter/16_mm_diameter/through_hole/10_mm_pitch/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`7BVK1R`** or the three words **rookie swing hope**.






## Drawing and model handoff

- **assembly** — Hold assembly. Verify maker, physical lead polarity, case bond, rear mounting and acoustic clearance. Check differential drive, waveform and duty cycle on U3 before applying power. Do not ground either output.
- **board evidence** — sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current U3 TCT40-16T in TCT40-16T_R (2 lands). Original EAGLE TCT40-16T/R transmitter U3, mirrored MR90, &#x00D8;1.20 mm drills on 10 mm centres. Positive 1 N$25, negative 2 N$24. Neither is grounded. Original Discretex TCT40-16T/R silkscreen marks pin 1 positive. No manufacturer specified. Do not merge the two board values. 1 positive N$25 to U5 UT3232G-S16-R pin 7 DOUT2. 2 negative N$24 to U5 pin 14 DOUT1. Neither lead grounded. Source positions U4 (10, 15.2) and U3 (35.5, 15.2) mm give 25.5 mm axis spacing and 9.5 mm nominal can clearance.
- **dimensions** — Diameter 16 mm by 12 mm body. Two diameter 1 mm leads on 10 mm centres project 10 mm for 22 mm total height before trimming. Nominal board clearance 0.20 mm across the drill diameter. No lead tolerances published.
- **land pattern** — Original EAGLE Discretex TCT40-16T/R pad centres X = -5 and +5, Y = 0 mm. Diameter 1.20 mm drills. Converted copper diameter 1.80 mm. Silkscreen diameter 16.2 mm. No production footprint assigned.
- **marking** — P. 1 photo shows no legible type or polarity mark. Do not apply the T or R suffix to the model.
- **model reference** — kicad_agents/ranked_reference_models.py rank 1067. Dimensioned can and full-length leads per p. 1. Rim radii, mesh, internal profile and material finish illustrative.
- **orientation** — Viewed from the component side before rotation, pad 1 on the left is positive in Discretex. Original board uses MR90 on the rear with grille facing away from PCB. No polarity cue shown in sensor drawing.
- **package reference** — SparkFun-hosted TCT40-16T/R piezoelectric ceramic ultrasonic sensor drawing p. 1. Open 40 kHz transmitter.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_sensor_ultrasonic_transmitter_16_mm_diameter_through_hole_10_mm_pitch_tct40_16t_interface` |
| Type | Sensor |
| Package / style | ultrasonic |
| Documented pins | 2 |


## Electrical specifications

| Property | Value |
| --- | --- |
| Acoustic response | 117 dB SPL minimum at 40 kHz relative to 0.02 mPa. P. 2 test diagram shows 300 mm spacing to microphone. Drive amplitude unspecified. |
| Drive limit | P. 4 lists 80 V maximum in both columns. Waveform, duty cycle and peak or RMS basis unspecified. No drive recommendation for the receiver. |
| Frequency tolerance khz | 0.5 |
| Nominal frequency khz | 40 |
| Operating temperature | -20 to +70 C |
| Pinout | 1 positive N$25 to U5 UT3232G-S16-R pin 7 DOUT2. 2 negative N$24 to U5 pin 14 DOUT1. Neither lead grounded. |
| Static capacitance | 2500 pF +/-30% at 1 kHz, below 1 V |
| Storage temperature | -40 to +80 C |





## Engineering drawings


[![Zio TCT40-16T ultrasonic transmitter, 10 mm lead pitch (board reference) A4 reference sheet](data/drawings/a4.png)](data/drawings/a4.pdf)

[A4 PDF](data/drawings/a4.pdf) · [Envelope dimensions](data/drawings/dimensions.svg) · [All views](data/drawings/contact_sheet.png) · [Pin schedule](data/drawings/pins.svg) · [Coverage and limitations](data/drawings/manifest.json)


The package and PCB views use independent orientations. Check the supplier drawing and assembly notes before fabrication.







## Purchasing notes

No verified manufacturer order. Hold assembly. Verify maker, physical lead polarity, case bond, rear mounting and acoustic clearance. Check differential drive, waveform and duty cycle on U3 before applying power. Do not ground either output.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Board Drill | 1.2 mm |
| Board Pad Diameter | 1.8 mm |
| Body Height | 12 mm |
| Diameter | 16 mm |
| Height | 22 mm |
| Lead Diameter | 1 mm |
| Lead Length | 10 mm |
| Lead Pitch | 10 mm |
| Silkscreen Diameter | 16.2 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Generic part number | `TCT40-16T` |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | + | passive |
| 2 | - | passive |






## Datasheet


[Datasheet (PDF)](https://cdn.sparkfun.com/assets/7/2/0/2/0/TCT40-16-T-R.pdf)

SparkFun TCT40-16-T-R.pdf. P. 1 package outline and photo. Pp. 2-3 test diagrams. P. 4 Launch-T column. Pp. 5-6 environmental tests. No manufacturer name or lead polarity diagram.




## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_sensor_ultrasonic_transmitter_16_mm_diameter_through_hole_10_mm_pitch_tct40_16t_interface)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `sensor` |
| 3 | `ultrasonic` |
| 4 | `transmitter` |
| 5 | `16_mm_diameter` |
| 6 | `through_hole` |
| 7 | `10_mm_pitch` |
| 8 | `tct40_16t_interface` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Square dimensions**<br>Compact package measurements in mm. | <img src="data/working_svg_square_dimensions_300.png" alt="Square dimensions" width="160"> | [SVG](data/working_svg_square_dimensions.svg) · [PNG](data/working_svg_square_dimensions.png) · [Preview](data/working_svg_square_dimensions_300.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **A4 engineering sheet** | <img src="data/drawings/a4_300.png" alt="A4 engineering sheet" width="160"> | [SVG](data/drawings/a4.svg) · [PDF](data/drawings/a4.pdf) · [PNG](data/drawings/a4.png) · [Preview](data/drawings/a4_300.png) |
| **Engineering drawing contact sheet** | <img src="data/drawings/contact_sheet.png" alt="Engineering drawing contact sheet" width="160"> | [PNG](data/drawings/contact_sheet.png) |
| **Package envelope dimensions** | <img src="data/drawings/dimensions_300.png" alt="Package envelope dimensions" width="160"> | [SVG](data/drawings/dimensions.svg) · [PNG](data/drawings/dimensions.png) · [Preview](data/drawings/dimensions_300.png) |
| **Part identification** | <img src="data/drawings/identification_300.png" alt="Part identification" width="160"> | [SVG](data/drawings/identification.svg) · [PNG](data/drawings/identification.png) · [Preview](data/drawings/identification_300.png) |
| **Drawing sources and limitations** | — | [JSON](data/drawings/manifest.json) |
| **Logical pin schedule** | <img src="data/drawings/pins_300.png" alt="Logical pin schedule" width="160"> | [SVG](data/drawings/pins.svg) · [PNG](data/drawings/pins.png) · [Preview](data/drawings/pins_300.png) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Square drawing sources and limitations** | — | [JSON](data/square_manifest.json) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_sensor_ultrasonic_transmitter_16_mm_diameter_through_hole_10_mm_pitch_tct40_16t_interface)



[Browse this category](../../navigation/electronic/sensor/ultrasonic/transmitter/16_mm_diameter/through_hole/10_mm_pitch/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).