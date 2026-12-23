# IR2136STRPBF and EPM1270T144C5N CAD evidence

## Infineon IR2136STRPBF

Previous browser research in `DISPLAY_RENDER_INFINEON_IR2136_SOIC28_RESEARCH.md` identifies the exact orderable on Infineon's product page as a wide-body 28-pin SOIC. It records the family package's body as 17.7–18.1 x 7.4–7.6 mm with 1.27 mm pitch. The source 10 x 5 mm is a generic placeholder. The current review did not have a readable manufacturer PDF to independently verify this drawing or all 28 electrical functions. Obtain a manufacturer-authored family sheet and verify pin numbers, supplies, three high-side and low-side driver channels, high-voltage clearances and package limits. Then assess the official SOIC-28W lands, courtyard and pin mapping. Project fallback is disabled and no CAD is approved. Default official silkscreen is accepted.

## Intel/Altera EPM1270T144C5N

Previous browser research in `DISPLAY_RENDER_INTEL_EPM1270_TQFP144_RESEARCH.md` cites Altera MAX II package information for a TQFP-144, 20 x 20 mm body and 0.5 mm pitch, with dimensions extracted from text rather than visually inspected. The installed `CPLD_Altera:EPM1270T144` symbol is a candidate, not a verified 144-pin bank map. The catalogue text's “1270 macrocells” is not established by the KiCad description of 1270 logic elements. Obtain the manufacturer T144 pin and bank map and verify every position, electrical type and power domain; visually verify the package drawing, maximum dimensions and land pattern and establish compatibility of the official LQFP candidate. Project fallback is disabled and no CAD is approved. Default official silkscreen is accepted.
