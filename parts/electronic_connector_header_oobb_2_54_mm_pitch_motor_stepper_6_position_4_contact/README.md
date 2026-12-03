# OOBB motor stepper header, 6 positions / 4 contacts

Display render and reference-model instructions. Geometry limitations are described below.

## Summary

Prepared `header_long` for a printed OOBB connector. Pins extend 6.25 mm from both faces of the 2.5 mm insulator, giving 15 mm overall length. The full plastic strip locates the contacts while selected pins are pushed out.

![OOBB motor stepper header, 6 positions / 4 contacts studio render](data/display_render/render.png)

Existing drawing-based OOBB header with contacts at positions [2, 3, 4, 5]; positions [1, 6] are empty. Black housing and gold-coloured contacts are illustrative. HOAUC drawing is a stock-family reference; exact manufacturer and finish are unspecified. Snap grooves and pin bevels are illustrative. Display only. Unmarked generic illustration.

[Render recipe and provenance](data/display_render/manifest.json) · [Model source](https://github.com/oomlout/oomp_electronic_version_5/blob/main/kicad_agents/display_model_long_header.py)

Model credit: Existing catalogue STEP and project display adapter. Project source; display-only geometry.

[Archived labelled reference illustration](data/archive/model_3d_render.png) · [Original illustration provenance](data/archive/model_3d_source.json)

## Details

**OOMP ID:** `electronic_connector_header_oobb_2_54_mm_pitch_motor_stepper_6_position_4_contact`

[STEP model](data/model_3d.step) · [Plastic STL](data/model_3d_body.stl) · [Contact STL](data/model_3d_pins.stl) · [Model provenance](data/model_3d_source.json)

Nominal geometry follows the HOAUC drawing HYC-1812011115 supplied by [LCSC C343639](https://www.lcsc.com/product-detail/C343639.html), MPN 1625-1140CNG0S150001. [Local manufacturer datasheet](data/datasheet.pdf) · [LCSC-hosted PDF](https://atta.szlcsc.com/upload/public/pdf/source/20260917/9F655738B2D4F4FC500A9931BECCBD77.pdf).

The drawing specifies 1–40 positions, 2.54 mm pitch, 6.25 mm at each end, a 2.5 mm insulator and 15 mm overall pin length. Snap grooves and tip bevels are illustrative where the drawing gives no feature dimensions. The snap grooves remain on the top and bottom of a horizontal strip; vertical models rotate the same geometry.

| Detail | Value |
| --- | --- |
| Contacts | 4 |
| Orientation | horizontal, count from negative X |
| Positions | 6 |
| Removed | [1, 6] |

LCSC C343639 supplies a **40-position strip**. The shorter generic `header_long` entries represent sections cut to length; they are not separate verified LCSC SKUs. Cut between plastic cells, keeping the pins centred so both exposed ends remain equal.


## Parts

| Starting part | Quantity per prepared strip |
| --- | ---: |
| [electronic_connector_header_long_2_54_mm_pitch_through_hole_6_pin](../electronic_connector_header_long_2_54_mm_pitch_through_hole_6_pin/) | 1 |

The prepared header is the starting strip after modification, not an additional purchased item.

## Assembly

Push out pins **1, 6**. Retain pins **2, 3, 4, 5** and keep the plastic strip intact.

Count from negative X, the key side for the basic, power and I²C types. Motor variants remove both end contacts symmetrically. Seat the strip across the plate, with one set of 6.25 mm ends facing forward and the equal rear ends inside the socket housing.

## Files

<!-- oomp-part-file-table -->

| Image type | Image | Link |
| --- | :---: | --- |
| **Studio render** | <img src="data/display_render/preview.webp" alt="Studio render" width="160"> | [PNG](data/display_render/render.png) · [Preview](data/display_render/preview.webp) |
| **Studio render sources and recipe** | — | [JSON](data/display_render/manifest.json) |
| **Reference CAD model** | — | [STEP](data/model_3d.step) |
| **Insulator mesh** | — | [STL](data/model_3d_body.stl) |
| **Contact mesh** | — | [STL](data/model_3d_pins.stl) |
| **Reference model render** | — | [PNG](data/model_3d_render.png) |
| **Reference model sources** | — | [JSON](data/model_3d_source.json) |
| **Model 3d render** | — | [PNG](data/archive/model_3d_render.png) |
| **Model 3d source** | — | [JSON](data/archive/model_3d_source.json) |
| **Manufacturer or supplier datasheet** | — | [PDF](data/datasheet.pdf) |
| **Web catalogue file index** | — | [YAML](web.yaml) |
| **Part definition and build recipe** | — | [YAML](working.yaml) |

<!-- /oomp-part-file-table -->

Regenerate with `python -m kicad_agents.header_oobb_3d`. Renders are produced by `render_wire_catalogue.py` in the sibling OOBB electronic project. This page is generated from the header reference template.