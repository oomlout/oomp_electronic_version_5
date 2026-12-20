# 10 mm radial LED package research

The generic catalogue records specify a 10 mm nominal diameter and the KiCad
`LED_THT:LED_D10.0mm` footprint, but no manufacturer or specific lens maker.
The footprint cites Kingbright's L-813SRC-x / L-813SRD-x drawing:
https://cdn-reichelt.de/documents/datenblatt/A500/LED10-4500RT%23KIN.pdf
(KDA0313, revision V.1, 17 September 2001, page 1). It shows a 10 mm lens,
11 mm flange, 13.5 mm body length, 2.54 mm lead spacing, and factory leads at
least 27 mm long, with the cathode identified by its shorter lead. The drawing
is a dimensional family reference, not proof of the generic records' exact
lens colour or of an individual manufacturer's product.

KiCad's `LED_THT.3dshapes/LED_D10.0mm.step` has SHA-256
`a0aacc9e1e22d95cc274881babb523f021670a37714b4b45a4a967f16d61f527`
and an overall envelope of 10.5 × 11 × 18.5 mm. It has a red lens and two
silver leads and is attributed in its header to kicad StepUp (2017). Its much
shorter overall length indicates shortened leads relative to the drawing. Face
bounds show a 10 mm lens, a 2 mm flange, a 13.5 mm flange-to-tip length and
two 5 mm leads on 2.54 mm centres. Both leads are the same length, unlike the
drawing's cathode lead; the flange flat remains on the pin-1 side. Treat the
leads as clipped and disclose that they are equal length. The model also lacks
the LED's internal die and bond wire. Lens colour and transparency are
illustrative for these unspecified generic parts; no body marking is established.
