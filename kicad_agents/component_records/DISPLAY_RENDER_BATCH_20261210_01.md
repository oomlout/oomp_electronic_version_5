# Display render batch 2026-12-10 01

Scope: existing generic 3 mm clear radial LEDs in blue, green, yellow and white,
plus the 5 mm blue clear candidate.
Preserve pre-existing renders and unrelated dirty work. Shared renderer and studio
are unchanged. A separate catalogue intake process was running during this batch.

The records `DISPLAY_RENDER_GENERIC_3MM_{BLUE,GREEN,YELLOW,WHITE}_CLEAR.md`
describe the evidence and representative package geometry. Each clear lens is
rendered independently; the named colour describes emission, not lens tint.
The generic package uses a visible cathode flange flat and unequal lead lengths.

## electronic_led_3_mm_blue_clear

State: delivered. The 700 px preview and the final 1,400 px studio and 480 px
thumbnail were reviewed. The full scalar render took 277.59 seconds. Studio hashes
and image integrity were checked; the 1,400 px mat and thumbnail were reviewed
lying on the side against the scale grid. Exact-ID publication and the runbook's
mat currency, README first-image and web primary-image checks passed. The backfill
ledger records delivery. Appearance is a generic illustration rather than a claim
of a specific manufacturer part.

## electronic_led_3_mm_green_clear

State: delivered. The scalar preview, final studio and side-lying mat were
reviewed. Publication and the mat, README and web delivery checks passed; the
ledger records delivery. The scalar final took 301.6 seconds and is in
`tmp/display_render/terra_backfill/3mm_green_clear_generic_final_corrected`. An
earlier final was stopped after fixing a colour typo in its evidence record; its
output is not deliverable. The recipe evidence hash was updated and the corrected
preview reviewed before restarting. Although LLVM reports available, the green preview
failed with `JIT session error: Failed to materialize symbols` under `auto`;
the scalar retry succeeded. `OOMP_RENDER_BACKEND=llvm` is not accepted. Use the
required full-quality settings and review each image.

## electronic_led_3_mm_yellow_clear

State: delivered. The preview, 270.53-second scalar studio final, and
side-lying mat were reviewed. Studio hashes and dimensions, exact-ID
publication, mat currency and primary README/web images passed; ledger updated.

## electronic_led_3_mm_white_clear

State: delivered. The preview, 264.54-second scalar studio final, and
side-lying mat were reviewed. Studio hashes and dimensions, exact-ID
publication, mat currency and primary README/web images passed; ledger updated.

## electronic_led_5_mm_blue_clear

State: delivered. The preview, 280.81-second scalar studio final, and
side-lying mat were reviewed. Studio hashes and dimensions, exact-ID
publication, mat currency and primary README/web images passed; ledger updated.
The reference manufacturer part is red, so it is cited only for representative
geometry, not as the blue part's identity.

## Remaining work

Update the backfill ledger only after each full delivery succeeds. Run the batch
validation in the Terra runbook and audit the remaining generic LEDs for further
easy package-family cases. All five selected parts are delivered in this batch.

## Validation so far

The runbook's three targeted pytest files passed: 40 passed, one dependency
deprecation warning. `git diff --check` scoped to this batch's tracked recipe and
blue part passed. Repository-wide `git diff --check` reports whitespace in the
separately edited WS2812B intake artifacts; those were left untouched.
