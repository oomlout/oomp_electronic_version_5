# Display render batch 2026-12-10 02

Scope: generic 5 mm green, yellow and white clear radial LEDs, plus generic
3 mm and 5 mm clear radial LEDs with unspecified emission. The preceding
batch is documented in `DISPLAY_RENDER_BATCH_20261210_01.md`. These parts have
no specified manufacturer, have clear unpowered lenses, and use the matching
3 mm or 5 mm KiCad footprint. The representative geometry is described in the
per-part evidence notes; it is not a claim of a specific manufacturer product.
The shared studio and renderer remain unchanged. Concurrent intake work must be
left intact; check before publication. Existing renders are not replaced.

## Green, yellow and white variants

State: green delivered. Its preview, 313.09-second scalar studio final and
side-lying mat were visually reviewed. Artifact hashes and dimensions, exact-ID
publication, mat currency and primary README/web images passed; ledger updated.
Yellow was delivered after studio and side-lying mat review, hash and size
validation, exact-ID publication, and delivery ledger update. White was delivered after review of its 364.99-second scalar final and
side-lying mat, hash and size validation, exact-ID publication, and ledger update.
For each remaining part,
stage and review a scalar preview, render full quality, verify artifact hashes and
dimensions, review the studio and side-lying mat images, publish the exact ID,
perform the mat delivery checks, then update the ledger. An LLVM attempt in the
preceding batch failed at JIT compilation; scalar is known to work.

## Unspecified-emission clear variants

The 3 mm and 5 mm source records specify clear lenses, no emission colour, and
matching KiCad footprints. Separate evidence and adapters are prepared. The
3 mm was delivered after preview, studio and side-lying mat review, artifact
hash and size checks, exact-ID publication and ledger update. The 5 mm recipe
was delivered after review of its 286.19-second final and side-lying mat,
hash and dimension validation, exact-ID publication, and ledger update.
Do not assign an emission colour or manufacturer.

## Validation

Record checks and outcomes as work progresses. The prior batch's runbook test
suite passed 40 tests; repository-wide `git diff --check` flagged separate
WS2812B intake files, which were left unchanged.

The generic LED intake convention in `ASTRA_PART_INTAKE.md` permits package-level
polarity cues without per-part datasheet lookup. For each remaining radial part, verify the cathode flange flat is visible
in the studio or mat view, and the mat pose is side-lying.
