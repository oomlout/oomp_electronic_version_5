# OOBB vertical 10 row header, 12 positions / 10 contacts

[Catalogue](../../navigation/README.md) · [Connectors](../../navigation/electronic/connector/README.md) · [Details](#details) · [Assembly](#assembly) · [Files](#files)


Find this part by its short code **`75Q9H`** or the three words **resist super half**.


Check the source drawing before using this illustrative model for mechanical design.

## Summary


Prepared `header_long` for a printed OOBB connector. Pins extend 6.25 mm from both faces of the 2.5 mm insulator, giving 15 mm overall length. The full plastic strip locates the contacts while selected pins are pushed out.





| Millimetre mat | Studio close-up |
| :---: | :---: |
| ![OOBB vertical 10 row header, 12 positions / 10 contacts on the millimetre mat](data/display_render/mat.png) | ![OOBB vertical 10 row header, 12 positions / 10 contacts studio render](data/display_render/render.png) |

[Plain studio close-up](data/display_render/render.png) · [Mat render settings](data/display_render/mat_manifest.json)


Existing drawing-based upright OOBB header with bottom-to-top contacts at positions [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]; positions [1, 12] are empty. Black housing and gold-coloured contacts are illustrative. HOAUC drawing is a stock-family reference; exact manufacturer and finish are unspecified. Snap grooves and pin bevels are illustrative. Display only. Unmarked generic illustration.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://github.com/oomlout/oomp_electronic_version_5/blob/main/kicad_agents/display_model_oobb_vertical.py)

Model credit: Existing catalogue STEP and project display adapter. Project source; display-only geometry.



![AI-generated header reference](data/model_3d_render.png)


## Details

**OOMP ID:** `electronic_connector_header_oobb_2_54_mm_pitch_vertical_10_row_12_position_10_contact`

[STEP model](data/model_3d.step) · [Plastic STL](data/model_3d_body.stl) · [Contact STL](data/model_3d_pins.stl) · [Model provenance](data/model_3d_source.json)


Nominal geometry follows the HOAUC drawing HYC-1812011115 supplied by [LCSC C343639](https://www.lcsc.com/product-detail/C343639.html), MPN 1625-1140CNG0S150001. [Local manufacturer datasheet](data/datasheet.pdf) · [LCSC-hosted PDF](https://atta.szlcsc.com/upload/public/pdf/source/20260917/9F655738B2D4F4FC500A9931BECCBD77.pdf).

The drawing specifies 1–40 positions, 2.54 mm pitch, 6.25 mm at each end, a 2.5 mm insulator and 15 mm overall pin length. Snap grooves and tip bevels are illustrative where the drawing gives no feature dimensions. The snap grooves remain on the top and bottom of a horizontal strip; vertical models rotate the same geometry.



| Detail | Value |
| --- | --- |
| Contacts | 10 |
| Orientation | vertical, count bottom to top |
| Positions | 12 |
| Removed | [1, 12] |




LCSC C343639 supplies a **40-position strip**. The shorter generic `header_long` entries represent sections cut to length; they are not separate verified LCSC SKUs. Cut between plastic cells, keeping the pins centred so both exposed ends remain equal.




![AI-generated three-strip vertical arrangement](data/model_3d_arrangement.png)


[Three-strip arrangement STEP](data/model_3d_3_strip.step) · [Three insulators STL](data/model_3d_3_strip_body.stl) · [All retained contacts STL](data/model_3d_3_strip_pins.stl)

This arrangement contains three copies of the individual strip, spaced 2.54 mm apart. It uses three stock headers, with no extra purchased components.


## Parts


| Starting part | Quantity per prepared strip |
| --- | ---: |
| [electronic_connector_header_long_2_54_mm_pitch_through_hole_12_pin](../electronic_connector_header_long_2_54_mm_pitch_through_hole_12_pin/) | 1 |

The prepared header is the starting strip after modification, not an additional purchased item.


## Assembly


Push out pins **1, 12**. Retain pins **2, 3, 4, 5, 6, 7, 8, 9, 10, 11** and keep the plastic strip intact.


Count from the bottom. Use three identical vertical strips side by side, with the empty bottom and top cells captured by the base and its included top retainer. Mate one three-way socket housing to each active row.



## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Measuring-mat render** | <img src="data/display_render/mat_preview.webp" alt="Measuring-mat render" width="160"> | [PNG](data/display_render/mat.png) · [Preview](data/display_render/mat_preview.webp) |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Pinout drawing**<br>Pin names and positions on the part. | <img src="data/working_svg_square_pins_300.png" alt="Pinout drawing" width="160"> | [SVG](data/working_svg_square_pins.svg) · [PNG](data/working_svg_square_pins.png) · [Preview](data/working_svg_square_pins_300.png) |
| **Assembly**<br>Component placement drawing. | <img src="data/working_svg_assembly_300.png" alt="Assembly" width="160"> | [SVG](data/working_svg_assembly.svg) · [PNG](data/working_svg_assembly.png) · [Preview](data/working_svg_assembly_300.png) |
| **Assembly pinout**<br>Placement drawing with the pins marked. | <img src="data/working_svg_assembly_pins_300.png" alt="Assembly pinout" width="160"> | [SVG](data/working_svg_assembly_pins.svg) · [PNG](data/working_svg_assembly_pins.png) · [Preview](data/working_svg_assembly_pins_300.png) |
| **Top view**<br>Package seen from above. | <img src="data/working_svg_top_300.png" alt="Top view" width="160"> | [SVG](data/working_svg_top.svg) · [PNG](data/working_svg_top.png) · [Preview](data/working_svg_top_300.png) |
| **Bottom view**<br>Package seen from below. | <img src="data/working_svg_bottom.svg" alt="Bottom view" width="160"> | [SVG](data/working_svg_bottom.svg) |
| **Side view**<br>Package profile. | <img src="data/working_svg_side_300.png" alt="Side view" width="160"> | [SVG](data/working_svg_side.svg) · [PNG](data/working_svg_side.png) · [Preview](data/working_svg_side_300.png) |
| **Outline**<br>External shape of the part. | <img src="data/working_svg_outline_300.png" alt="Outline" width="160"> | [SVG](data/working_svg_outline.svg) · [PNG](data/working_svg_outline.png) · [Preview](data/working_svg_outline_300.png) |
| **Dimensions**<br>Package outline with dimension arrows. | <img src="data/working_svg_dimensioned_300.png" alt="Dimensions" width="160"> | [SVG](data/working_svg_dimensioned.svg) · [PNG](data/working_svg_dimensioned.png) · [Preview](data/working_svg_dimensioned_300.png) |
| **Dimensions with labels**<br>Labelled package measurements. | <img src="data/working_svg_dimensioned_titles_300.png" alt="Dimensions with labels" width="160"> | [SVG](data/working_svg_dimensioned_titles.svg) · [PNG](data/working_svg_dimensioned_titles.png) · [Preview](data/working_svg_dimensioned_titles_300.png) |
| **Square summary**<br>Component identification card. | <img src="data/working_svg_square_300.png" alt="Square summary" width="160"> | [SVG](data/working_svg_square.svg) · [PNG](data/working_svg_square.png) · [Preview](data/working_svg_square_300.png) |
| **Part ID**<br>Drawing labelled with the OOMP catalogue ID. | <img src="data/working_svg_part_id_300.png" alt="Part ID" width="160"> | [SVG](data/working_svg_part_id.svg) · [PNG](data/working_svg_part_id.png) · [Preview](data/working_svg_part_id_300.png) |
| **MD5 alpha**<br>Drawing labelled with the short OOMP code. | <img src="data/working_svg_md5_6_alpha_300.png" alt="MD5 alpha" width="160"> | [SVG](data/working_svg_md5_6_alpha.svg) · [PNG](data/working_svg_md5_6_alpha.png) · [Preview](data/working_svg_md5_6_alpha_300.png) |
| **BIP 39 words**<br>Drawing labelled with the three-word identifier. | <img src="data/working_svg_bip_39_3_word_300.png" alt="BIP 39 words" width="160"> | [SVG](data/working_svg_bip_39_3_word.svg) · [PNG](data/working_svg_bip_39_3_word.png) · [Preview](data/working_svg_bip_39_3_word_300.png) |
| **Diagram contact sheet**<br>Component drawings together in one image. | <img src="data/working_svg_contact_sheet.png" alt="Diagram contact sheet" width="160"> | [PNG](data/working_svg_contact_sheet.png) |
| **KiCad library guide** | — | [MD](data/kicad/README.md) |
| **KiCad availability and source masters** | — | [JSON](data/kicad/manifest.json) · [YAML](data/kicad/manifest.yaml) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Measuring-mat render settings** | — | [JSON](data/display_render/mat_manifest.json) |
| **Reference CAD model** | — | [STEP](data/model_3d.step) |
| **Three-strip assembly model** | — | [STEP](data/model_3d_3_strip.step) |
| **Three-strip insulator mesh** | — | [STL](data/model_3d_3_strip_body.stl) |
| **Three-strip contact mesh** | — | [STL](data/model_3d_3_strip_pins.stl) |
| **Three-strip assembly render** | — | [PNG](data/model_3d_arrangement.png) |
| **Insulator mesh** | — | [STL](data/model_3d_body.stl) |
| **Contact mesh** | — | [STL](data/model_3d_pins.stl) |
| **Reference model render** | — | [PNG](data/model_3d_render.png) |
| **Reference model sources** | — | [JSON](data/model_3d_source.json) |
| **Model 3d arrangement** | — | [PNG](data/archive/model_3d_arrangement.png) |
| **Model 3d render** | — | [PNG](data/archive/model_3d_render.png) |
| **Model 3d source** | — | [JSON](data/archive/model_3d_source.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Drawer label data** | — | [YAML](data/label_drawer.yaml) |
| **Small drawer label** | <img src="label_drawer_1_5x1.svg" alt="Small drawer label" width="160"> | [SVG](label_drawer_1_5x1.svg) |
| **Large drawer label** | <img src="label_drawer_3x2.svg" alt="Large drawer label" width="160"> | [SVG](label_drawer_3x2.svg) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->

[OOMP Electronics](../../README.md) · [How to update a part](../../ADDING_COMPONENTS.md) · [Back to details](#details)

Make All uses the [header reference template](../../source_file/template_jinja/header_reference/working.md.j2). See the [header model generator](../../kicad_agents/header_oobb_3d.py) for the reference geometry.