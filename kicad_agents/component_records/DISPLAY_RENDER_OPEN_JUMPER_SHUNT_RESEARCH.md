# Open-top jumper shunts: exact drawing and model review

These are two separate 1×2 black shunts; pitch and dimensions are different.
Both source PDFs were already present locally with their acquisition metadata.
The existing metadata records `direct_download_curl`; this review did not make
a download and must not relabel that historical acquisition as browser capture.

## 2.54 mm: C5305

`electronic_connector_jumper_shunt_2_54_mm_pitch_open_style_2_pin_boomele_boom_precision_elec_2_54short_circuit_cap_opening`
has a one-page local drawing, SHA-256
`002b555df3acab7a1739418581343290f2446288837daf96d16c8441cdf06d72`.
Its open-type view gives 5.0 mm width along the contacts, 2.38 mm depth,
6.0 mm height, 2.54 mm contact pitch, and a 1.54 mm wide top opening with
2.35 mm drop. The drawing distinguishes the open, closed and handled styles;
do not substitute either of the latter. The distributor source record calls
this exact choice black and unshrouded. The drawing allows tin or gold over
nickel, so the exact contact plating is not established.

## 2.00 mm: C5664

`electronic_connector_jumper_shunt_2_mm_pitch_open_style_2_pin_boomele_boom_precision_elec_2_0_short_circuitcap`
has a one-page local drawing, SHA-256
`6cf51793ff4fdda06c8b01cf640da1d59f1279917b0e38b95570a9a66ab34fbe`.
Its open-type view gives 4.0 mm width along the contacts, 2.0 mm body depth,
3.5 mm height, 2.0 mm pitch and a 1.8 mm top-opening drop. The exact notch
width is not dimensioned. The distributor record describes it as black and
unshrouded. This drawing also permits tin or gold contacts; exact plating is
not established.

Both source records previously contained the same 10 × 5 mm placeholder; the
`dimensions_mm` fields were corrected to their respective open-type drawing
envelopes and the generated catalogue pages must be refreshed during individual
publication. Other derived diagrams or shared indexes may still need their own
targeted reconciliation; do not claim they were refreshed merely because the
source records changed.

`display_model_open_shunt.py` is a preliminary procedural display model with
an open top, two internal spring contacts and their common conductive bridge;
it depicts the unfitted shunt without pins or PCB. The spring, bridge and
undimensioned notch details are illustrative and are not manufacturing CAD.
Choose a neutral metallic appearance without asserting an exact plating, and
check geometry, previews, final images, source hashes and generated pages for
each exact ID independently before declaring either complete.
