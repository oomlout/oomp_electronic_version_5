# Reviewed TSSOP-14 model recovery

On 2026-12-15 the exact model reviewed in
[the original preparation](DISPLAY_RENDER_NEXPERIA_TSSOP14_PREPARATION.md)
was recovered using the browser Download control on the
[KiCad 10.0.8 model page](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/10.0.8/Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step).
The 198,789-byte file has SHA-256
`3ee5786aae56190997aa793ba3cfc003fd616782770e29719b4562f012982245`.
Its STEP header identifies KiCad's CC BY-SA 4.0 licence with the KiCad library
exception; see the [library licence](https://www.kicad.org/libraries/license/).

To reproduce on another machine, browser-download that tagged file and verify
its SHA-256 before placing it under a versioned cache directory at
`Package_SO.3dshapes/TSSOP-14_4.4x5mm_P0.65mm.step`. For an individual TSSOP
build, set `OOMP_KICAD_3DMODEL_DIR` to that cache root in the build process only.
The override replaces, rather than extends, KiCad's normal model search. Do not
set a one-model cache as a system or persistent environment variable. Never
replace a recipe's expected digest merely to accept different bytes.
