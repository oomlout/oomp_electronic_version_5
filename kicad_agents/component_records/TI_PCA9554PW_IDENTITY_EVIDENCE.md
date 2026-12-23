# TI PCA9554PW identity and package review

The catalogue records `PCA9554PW`, without an ordering suffix or confirmed
purchase number. The [TI PCA9554 datasheet](https://www.ti.com/lit/ds/symlink/pca9554.pdf),
saved as `tmp/terra_cad/sheets/ti_pca9554.pdf`, PDF p27 lists PCA9554PWR,
PCA9554PWR.A and PCA9554PWR.B as orderable PW TSSOP devices; it does not
list the exact catalogue string PCA9554PW. Confirm the intended purchasing
identity before selecting one of those orderables or changing the catalogue ID.

The same datasheet p4 defines the 16 PW pins and electrical functions. The
installed `Interface_Expansion:TCA9554PW` symbol has the same pin numbers
and types, including open-collector INT and bidirectional SDA; its pin 16
is named VDD rather than TI's VCC. Once the orderable identity is established,
adapt that name and revalidate the selected symbol rather than claiming the
two part numbers are identical.

The PW0016A package drawing and example lands on pp35–36 match those used in
the ADS1219IPW review: 1.5 × 0.45 mm pads, 0.65 mm pitch, 5.8 mm row spacing;
maximum 5.1 mm body length plus 0.15 mm protrusion per end. The guarded
`ti_pw16_example_lands` implementation already covers these dimensions, but
its selection guard currently permits only the fully identified ADS1219IPW.
Extend that guard only after the exact PCA9554 orderable is confirmed. No CAD
assets were approved for the unresolved identity; fallback remains disabled.
