# Harwin M20-106 1–5 source PDF restoration

On 2026-12-03 the source folders below were missing `datasheet.pdf`, while each
corresponding generated catalogue folder retained a byte-identical copy of the
manufacturer drawing. Before copying, each generated file's PDF header and
SHA-256 were checked against its source folder's existing
`datasheet_source.yaml`, which records the original browser download and Harwin
source URL. Each missing source file was then created exclusively from its own
local generated copy and re-hashed. No new download occurred, and no existing
file or provenance record was replaced.

All five restored PDFs have SHA-256
`9c3ea7005b5b710f73cac545866fd7e37c26005aa1e26b5f7b511fdc16104c9b`.

- `electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100`
- `electronic_connector_header_2_54_mm_pitch_housing_2_pin_black_harwin_m20_1060200`
- `electronic_connector_header_2_54_mm_pitch_housing_3_pin_black_harwin_m20_1060300`
- `electronic_connector_header_2_54_mm_pitch_housing_4_pin_black_harwin_m20_1060400`
- `electronic_connector_header_2_54_mm_pitch_housing_5_pin_black_harwin_m20_1060500`

The existing per-part provenance identifies a Chrome browser download and the
original Harwin source URL. These restored bytes were recovered locally from
the corresponding generated catalogue directories; the restoration itself is
not a fresh browser acquisition.
