# Two-position 3.5 mm terminal-block render evidence

Checked 2026-12-03; no manufacturer file was downloaded in this check.

## `electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_te_connectivity_1776275_2`

[TE's exact 1776275-2 product page](https://www.te.com/en/product-1776275-2.html) identifies two positions at 3.5 mm pitch, blue PA66, side wire entry, through-hole solder tails, brass contacts with tin plating and steel screws. It lists an exact customer-view STEP archive, `ENG_CVM_CVM_1776275-2_A_c-1776275-2-a.3d_stp.zip`, and a 3D PDF. These are promising manufacturer sources, but neither is locally captured or inspected, and the model's license and colour regions remain to be reviewed. Follow the established in-app-browser download/provenance workflow before using them; do not claim the model has been acquired.

An in-app browser attempt to open that product page on 2026-12-03 timed out during initialization. The web research view could read the product listing, but did not acquire or inspect the CAD archive. Reattempt the browser workflow when it is available.

The current source record's nominal dimensions and drawing notes are explicitly borrowed from DORABO DB301V-3.5-2P-GN-S, while its selected KiCad footprint is for 4Ucon 10693. Neither establishes the exact TE body dimensions. TE describes **side** wire entry, whereas the selected 4Ucon footprint's description says **top** entry. Do not render either substitute as an exact TE part. Compare the manufacturer's customer drawing and STEP, then separately reconcile the existing dimensional and footprint data before rendering. The catalogue record points to a TE customer drawing URL; its source directory contains only `working.yaml` and two label files, and no matching `1776275` file was found in Downloads during this check.

## `electronic_connector_terminal_block_3_5_mm_pitch_through_hole_2_pin_blue_screw_terminal_1x02_p3_5_mm_blue`

The generic entry has no verified manufacturer or local drawing in the connector ledger. Its 10 × 5 mm nominal dimensions differ from the 8 × 8.3 mm example [documented for KiCad's 4Ucon 10693 footprint](https://kicad.github.io/footprints/TerminalBlock_4Ucon.html), and the referenced 4Ucon 3D model is not installed. The footprint specifies top wire entry but does not establish the generic item's actual height, screw access, or remaining geometry. Obtain an appropriate primary drawing or clearly establish which example the record represents before creating a display model; record any illustrative assumptions. The exact TE part above is not evidence that this generic blue entry is the same article.
