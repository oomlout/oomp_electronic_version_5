# Toshiba TC7S14FU,LF CAD review

The catalogue identifies Toshiba `TC7S14FU,LF` (JLCPCB/LCSC C7032). Toshiba's
[product page](https://toshiba.semicon-storage.com/us/semiconductor/product/general-purpose-logic-ics/detail.TC7S14FU.html)
lists that orderable example and the SOT-353 package. The manufacturer's
[TC7S14F/FU datasheet](https://toshiba.semicon-storage.com/info/TC7S14F_datasheet_en_20140301.pdf?did=20193&prodName=TC7S14F)
shows the FU package on page 1 and the top-view pin assignment on page 2.
The cached copy examined is `tmp/terra_cad/sheets/j449.pdf`.

Page 2 specifies 1 NC, 2 input A, 3 GND, 4 inverted output Y and 5 VCC,
with Schmitt-trigger input. The installed `74xGxx:74LVC1G14` master has these
numbered functions, no-connect pin 1, input pin 2, power inputs 3 and 5,
and inverted output pin 4. The master is used for the symbol geometry and
pin functions only; its device name does not imply that this Toshiba part has
the electrical ratings of an LVC device. Refer to the Toshiba datasheet for
electrical characteristics. No footprint is associated with this symbol.

The official `Package_TO_SOT_SMD:SOT-353_SC-70-5` footprint remains a candidate,
not an approved asset. Toshiba's page 5 drawing specifies a 2.0 ± 0.2 mm body
length, 1.30 ± 0.10 mm outer-lead pitch span and 0.20 +0.10/-0.05 mm lead
width. At independent extreme values, a lead edge can reach 0.85 mm from
the centre; the candidate outer 0.35 mm-wide pad at 0.65 mm reaches 0.825 mm.
The stepped courtyard reaches only ±1.10 mm at the body end, equal to the
maximum 2.20 mm body length. Obtain manufacturer land guidance or a justified
lead-fit solution, and a courtyard with appropriate assembly margin, before
approving the footprint. The owner accepts default official silkscreen.

The existing catalogue 10 × 5 mm dimensions are unrelated SVG defaults and
must not be used for land or assembly decisions. A separate display recipe
documents this discrepancy; its illustrative 3D model is not a footprint.
Project fallback stays disabled.
