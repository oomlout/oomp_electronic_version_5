# Straight header existing images: positions 1, 7, 8, 9 and 18

Each existing image was individually inspected. These images identify themselves as AI-generated CAD illustrations; the pages do not provide a corresponding `model_3d_source.yaml` provenance record. The catalogue uses a shared Ckmtw family drawing and a Samtec product reference while listing different manufacturer parts. The reference is not sufficient by itself to confirm exact pin lengths or plating for those specific MPNs. Resolve exact identity and drawing before publishing a new studio render.

- `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`: listed manufacturer Megastar(兆星), MPN `ZX-PZ2.54-1-1PZZ`; drawing is a family comparison, exact dimensions and finish need confirmation.
- `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`: listed manufacturer XUNPU(讯普), MPN `PH2.54-01-07PZD`; drawing is a family comparison, exact dimensions and finish need confirmation.
- `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`: listed manufacturer XFCN(兴飞), MPN `PZ254V-12-8P`; drawing is a family comparison, exact dimensions and finish need confirmation.
- `electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`: listed manufacturer kinghelm(金航标), MPN `KH-2.54PH180-1X9P-L11.5`; drawing is a family comparison, exact dimensions and finish need confirmation.
- `electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`: listed manufacturer XFCN(兴飞), MPN `PZ254R-11-18P`; drawing is a family comparison, exact dimensions and finish need confirmation.

The 18-position MPN `PZ254R-11-18P` also requires orientation verification against its exact manufacturer record before adopting a vertical model.

Additional identity checks:

- `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`: the listed
  XFCN `PZ254V-12-8P` is described by [LCSC](https://www.lcsc.com/product-detail/C492421.html)
  as a **2 × 4 dual-row** part, conflicting with this ID's 1 × 8 image and
  selected footprint. Hold any exact-part render until the catalogue identity
  is corrected or a proper single-row MPN is established.
- `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`: Megastar's
  [product family page](https://www.zx-precise.com/product/348.html) lists
  `ZX-PZ2.54-1-1PZZ`; [JLCPCB](https://jlcpcb.com/partdetail/ZX-PZ2.54-1-1PZZ/C7501259)
  describes one row, 2.5 mm insulator, 6 mm mating pin and 3 mm tail. These
  are useful leads; compare the exact manufacturer's drawing before a final.
- `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`:
  [JLCPCB](https://jlcpcb.com/partdetail/XUNPU-PH2_54_0107PZD/C7501585)
  describes the listed XUNPU part as a 1 × 7, 2.5 mm insulator, 6 mm mating
  pin, 3 mm tail and gold-coloured contacts. Exact drawing remains to review.
- `electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`: the exact
  XFCN `PZ254R-11-18P` orientation remains unverified. A
  [related 2-position PZ254R-11 part](https://jlc.com.vn/linh-kien/pin-headers/)
  is listed as right-angle, which raises a specific conflict with the
  vertical catalogue footprint; it does not prove the 18-position variant's
  orientation. Locate the exact drawing or product listing before use.
