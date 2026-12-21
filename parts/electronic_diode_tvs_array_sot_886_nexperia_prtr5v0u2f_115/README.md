# Nexperia PRTR5V0U2F,115 dual-line ESD protection (XSON-6)

[Catalogue](../../navigation/README.md) · [Browse this category](../../navigation/electronic/diode/tvs_array/sot_886/nexperia/README.md) · [At a glance](#at-a-glance) · [Pins](#pins) · [Datasheet](#datasheet) · [Files](#files)

Find this part by its short code **`6YF4BJ`** or the three words **rather debate sell**.






## Drawing and model handoff

- **board evidence** — The queue estimates 19 positions across 18 projects. Individual board matches remain unconfirmed without inspecting each board file.
- **dimensions** — Body is basic 1.45 mm length x 1.0 mm width with max height 0.5 mm above seating plane. Footprint occupied area is 1.700 x 1.250 mm.
- **model reference** — No KiCad symbol or footprint for SOT886/XSON-6 dual ESD found in official libraries (Package_DFN_QFN, Package_TO_SOT_SMD, Power_Protection searched exhaustively). Model and symbol creation needed.
- **open questions** — Solder mask clearance and pad spacing details should be confirmed with the foundry datasheet annex SOT886 (available from Nexperia). The exact pin-1 marking on the device body is not shown in the datasheet outline; marking code PF is documented but its placement on the package top is not dimensioned.
- **orientation** — Bottom view in datasheet: pins 1, 2, 3 on one long side (left to right), pins 6, 5, 4 on opposite long side. Pin 1 is I/O1.
- **package reference** — Nexperia PRTR5V0U2F_PRTR5V0U2K_2 Rev. 02, Fig 6 (p. 8) for SOT886 package outline and Fig 8 (p. 9) for the reflow soldering footprint.
- **terminals** — Six XSON terminations - no projecting leads, all four sides have terminals. Solder lands are 0.425 x 0.325 mm each (x6). Reflow soldering is the only recommended method per p. 9.


[KiCad model availability, sources and placement](data/intake_assets.yaml)



## At a glance

| Detail | Value |
| --- | --- |
| OOMP ID | `electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115` |
| Type | Diode |
| Package / style | sot 886 |
| Length &#x00D7; width | 1.45 &#x00D7; 1.0 mm |
| Documented pins | 6 |








## Purchasing notes

The ,115 suffix specifies SOT886/XSON-6(1x1.5) package with T1 normal taping on 4 mm pitch, 8 mm tape and reel (5000 per reel). Dual-channel rail-to-rail ESD protection rated to 8 kV contact discharge (IEC 61000-4-2, level 4). AEC-Q101 qualified. Unidirectional channels. Standoff voltage 5.5 V max, breakdown 9 V typ. Operating temperature -40 to +85 deg C.







## General dimensions

| Measurement | Value |
| --- | ---: |
| Length | 1.45 mm |
| Maximum Height | 0.5 mm |
| Overall Width Across Leads | 1.7 mm |
| Width | 1.0 mm |




## Identifiers

| Identifier | Value |
| --- | --- |
| Manufacturer part number | `PRTR5V0U2F,115` |
| LCSC | [`C478118`](https://www.lcsc.com/product-detail/C478118.html) |
| JLCPCB | [`C478118`](https://jlcpcb.com/partdetail/C478118) |
| DigiKey | [`1727-4161-2-ND`](https://www.digikey.com/en/products/result?keywords=1727-4161-2-ND) |




## Pins

| Pin | Name | Type |
| ---: | --- | --- |
| 1 | I/O1 | signal |
| 2 | GND | gnd |
| 3 | I/O2 | signal |
| 4 | I/O2 | signal |
| 5 | VCC | power_in |
| 6 | I/O1 | signal |






## Datasheet


[Datasheet (PDF)](https://assets.nexperia.com/documents/data-sheet/PRTR5V0U2F_PRTR5V0U2K.pdf) · [Part listing](https://www.lcsc.com/product-detail/C478118.html)

Nexperia PRTR5V0U2F_PRTR5V0U2K_2 Rev. 02, 19 February 2009, 12 pages. Table 3 (p. 2) gives the six-pin pinout for SOT886. Table 4 (p. 3) confirms PRTR5V0U2F in XSON-6/SOT886 with body 1 x 1.45 x 0.5 mm. Table 5 (p. 3) gives marking code "PF". Fig 6 (p. 8) is the package outline drawing. Fig 8 (p. 9) is the reflow soldering footprint. DigiKey listing 1727-4161-2-ND identifies the reel SKU; part is discontinued at DigiKey but LCSC has 80,000+ in stock.




## Used in projects

[Browse confirmed project usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html#electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115)



<details>
<summary>Classification</summary>

| Level | Value |
| --- | --- |
| 1 | `electronic` |
| 2 | `diode` |
| 3 | `tvs_array` |
| 4 | `sot_886` |
| 14 | `nexperia` |
| 15 | `prtr5v0u2f_115` |

</details>


## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Intake assets** | — | [YAML](data/intake_assets.yaml) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->


[View this part on GitHub](https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115)



[Browse this category](../../navigation/electronic/diode/tvs_array/sot_886/nexperia/README.md)


---

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to part details](#at-a-glance)

Roboclick generates this page from the part definition and the [component template](../../source_file/template_jinja/oomp_category/template_jinja_markdown/working.md.j2).