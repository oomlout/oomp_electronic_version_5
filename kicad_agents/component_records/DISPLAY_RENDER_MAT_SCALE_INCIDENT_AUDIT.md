# Mat scale incident: initial connector review

The first image explicitly identified by the conversation was the 20-position
JST XH (`b20b_xh_a`), delivered immediately before the initial scale report.
Its installed `data/display_render/mat.png` was visually rechecked: the
connector follows the grid and spans most of the labelled 60 mm grid. The
manufacturer drawing specifies a 52.4 mm housing, and the reconstructed scene
measures 52.4 mm with a 1 mm grid. Its large appearance is therefore expected
for that particular part; a blanket downscaling would make it inaccurate.
This conclusion does not establish the scale of other images. The subsequent
report concerned headers as well, so continue the family-by-family audit and
correct any independently established mismatches.

The following initial four-part sample is not a completed physical scale audit.
Review the recent backfill as directed in the Terra runbook before continuing
the queue. Subsequent checks and corrections are recorded below.

| Connector | Preliminary observation | Remaining work |
| --- | --- | --- |
| `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Source record specifies 25.4 mm body length and 2.54 mm pitch; Blender import measures 2.54 × 25.4 × 11.54 mm. | The record notes the generic model's 2.54 mm width differs from its 2.48 mm source width; resolve against source tolerances. |
| `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_20_pin_jst_sm20b_srss_tb` | [JST drawing research](DISPLAY_RENDER_JST_SH_SIDE_12_20_RESEARCH.md) specifies 22 mm body width, 4.25 mm body depth and 2.9 mm height; Blender import measures 22 × 4.95 × 2.96 mm including foot extension and standoff. | Check detailed geometry and tolerances. |
| `electronic_connector_jst_xh_2_5_mm_pitch_through_hole_20_pin_jst_b20b_xh_a` | [JST drawing research](DISPLAY_RENDER_JST_XH_VERTICAL_12_20_RESEARCH.md) specifies 52.4 mm width, 5.75 mm depth, 7 mm height and 3.4 mm tails; Blender import measures 52.4 × 5.75 × 10.4 mm including tails. | Check detailed geometry and tolerances. |
| `electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_28_pin` | Part record specifies 71.12 mm width; Blender import on the extended mat measures 5.54 × 71.12 × 10.36 mm. Its extended grid has 1 mm spacing in both axes. | Check detailed geometry and tolerances. |

Measurements used the mat package's imported OBJ meshes and unit transform in
the Blender scene, as in the renderer. Grid line centers are 1 mm apart on both
axes; 2 mm gaps in the minor-line mesh occur where heavier 5 mm lines replace
them. The user-requested further check of recent families remains open. No
wrong-scale example was established in these four, so none was rescaled.
Continue across recent connector
and other backfill families, and fix any confirmed failures.

Among 867 installed mat manifests, all record the same underlying mat scene;
861 use the current standard mat Blender script and six use the prior version.
Comparison of those scripts shows unchanged model scaling and adds sideways
radial LED placement. Fifteen manifests use the extended mat script. The
extended-mat scene and the 28-pin model were checked directly above; this does
not establish that every image accurately represents its source dimensions.

The historical renderer matching SHA-256 `1ca32ec076d318892217b69b94697e503f7ee518cf4031043faf3f7c242629af` was recovered byte-for-byte from git commit `9c3815bcc364932724f8fc68f2a17199b2a9cbff` into `source_file/display_render/renderer_versions`, restoring package preparation for the two JST samples.

## Additional screening

The installed JST XH 12, 13, 14, 15, 16 and 20 position models were
individually reconstructed in the mat scene. Their measured housing widths
were 32.4, 34.9, 37.4, 39.9, 42.4 and 52.4 mm respectively; each housing
measured 5.75 mm deep and 7 mm high. These dimensions match the family drawing
linked above. Each reconstructed grid had 1 mm spacing. The 16-position image
was also visually inspected and its span is consistent with the ruler.

The JST SH side-entry 12, 13, 14, 15 and 20 position models were likewise
reconstructed in the mat scene. Their measured housings were respectively 14,
15, 16, 17 and 22 mm wide, all 4.25 mm deep and 2.9 mm high, matching the
family drawing research. Their terminals bring overall depth to 4.95 mm; each
grid had 1 mm spacing. The 15-position image was visually inspected and is
consistent with the ruler. These checks establish housing scale for these
eleven models, not every feature or every image in either family.

Manifest bounds were screened for 89 through-hole 2.54 mm headers against
nominal length computed from positions per row. All matched within 0.05 mm
after accounting for the six-pin dual-row connector having three positions per
row (7.62 mm, not 15.24 mm). This is a screening check only: it does not
verify the actual scene geometry, pitch, source tolerances or image.

An oversized-envelope screen covered 526 mat manifests with common imperial
SMD package codes. The eight flagged records are four-element 0603 resistor
arrays with a 3.2 × 1.6 mm envelope; the code describes an individual element,
not the full array. The other 518 did not exceed 1.5 times the nominal package
length, but this screen does not rule out smaller errors, wrong axis sizes,
incorrect model-to-grid scale, or incorrect use of package codes. It is not
a completed audit.

A further screen compared all 118 connector mat manifest envelopes with their
part records' length and width. Eight short headers had an overall dimension
over 1.5 times the recorded housing length: the seven 1–3 pin single-row or
right-angle cases and the six-pin dual-row header have long leads that extend
past the housing. These require feature-by-feature checks rather than scaling
the whole part to the housing dimensions. The remaining 110 did not cross
this coarse threshold; this does not check smaller errors or certify their
model-to-grid scales.

An additional two-axis envelope screen compared all 118 connector mat
manifest bounds with each record's length and width, trying all axis pairings
and flagging a best-match error over 30%. It flagged 69 right-angle headers;
their recorded dimensions describe housings while the envelopes also include
bent pins, so these are candidates for feature-level inspection, not proven
scale failures. The other 49 passed this coarse threshold. Axis pairing and
whole-part envelopes can hide errors, and neither result validates the image,
the source record, or the precise dimensions.

For the ten-position short- and long-pin right-angle headers, Blender measured
each coating envelope at 2.54 × 25.4 × 2.54 mm. The family reference records a
2.50 mm carrier and a 25.4 mm nominal ten-position length; the 0.04 mm carrier
difference requires tolerance review. The whole models extend to 10.36 × 25.4
× 5.54 mm and 5.54 × 25.4 × 10.36 mm respectively because the bent terminals
extend outside the carrier. Both reconstructed grids measured 1 mm. Their
installed full-size images were inspected and the carrier lengths appear
consistent with about 2.5 cm on the labelled mats; this does not certify pin
lengths or establish the scale of the remaining variants.

Five additional short-tail right-angle header imports were measured in the
actual mat setup. For 1, 5, 20, 30 and 40 positions, their coating lengths
are 2.54, 12.7, 50.8, 76.2 and 101.6 mm respectively, consistent with the
2.54 mm pitch and one-pitch-per-position carrier design. The first three use
the 60 mm grid; the 30- and 40-position examples use the extended 120 mm grid.
All reconstructed grids have 1 mm spacing. The installed 30- and 40-position
full-size images were inspected and their lengths appear consistent with the
extended mat's centimetre markings. This is a sample, not a check of every
variant or of each pin's mechanical dimensions.

The entire installed 1–40 position short-tail family was then reconstructed
in Blender. All 40 coating lengths matched 2.54 mm per position within
0.05 mm, and every selected grid had 1 mm spacing. This checks carrier length
and grid geometry, not every pin or every delivered image.

The 25-position short-tail image exposed a distinct framing problem: its
63.5 mm carrier was correctly sized but extended outside the 60 mm grid and
overlapped the mat branding. Eight installed 24–27-position short- and
long-tail headers had footprints over 60 mm and at most 70 mm, so the former
70 mm threshold selected the smaller mat. The selector now uses the extended
mat when a footprint exceeds 60 mm, or a connector exceeds 58 mm, with
unchanged model-to-grid scale. All eight images were regenerated, their full-size views and thumbnails were
inspected, and their local catalogue pages refreshed. Their housing lengths
are 60.96, 63.5, 66.04 and 68.58 mm for each tail variant, consistent with
the 2.54 mm pitch and position count. The four long-tail models were also
reconstructed on the extended mat: those housing lengths matched and the
grid spacing was 1 mm in both directions. The short-tail family measurements
above verify the same lengths; the extended grid was separately checked on
the larger family examples. All eight mat manifests passed `current()`,
recorded the extended renderer, and their READMEs lead with the mat image.
The broader recent-render scale audit remains outstanding.

The long-tail right-angle headers at 11–22 and 29 positions were also
individually reconstructed in the mat scene. Their coating lengths are
respectively 27.94, 30.48, 33.02, 35.56, 38.10, 40.64, 43.18, 45.72,
48.26, 50.80, 53.34, 55.88 and 73.66 mm, matching 2.54 mm times the
position count; each coating cross-section is 2.54 × 2.54 mm. The actual
grid spacing is 1 mm in both axes, including the extended mat for 29 pins.
All 13 installed full-size mat images were inspected individually; no obvious
clipping or branding overlap was observed. Each installed thumbnail was
regenerated in memory using the specified thumbnail dimensions and encoder
settings and matched its installed WebP byte for byte. Individual pitch
measurements are still needed. The 2.54 mm carrier versus the family
reference's 2.50 mm nominal width remains a tolerance question.

The short-tail 20–23-position images and the 23-position long-tail image were
also inspected around the cutoff. The 23-position short-tail carrier previously
overlapped the `oomlout` branding. Both 23-position variants were regenerated
on the extended mat, inspected at full size and thumbnail size, and their
local catalogue pages refreshed. Independent scene measurements confirm each
carrier is 58.42 mm long and the grid spacing is 1 mm. The connector-specific
58 mm threshold provides clearance without moving unrelated narrow leaded
diodes with approximately 58.6 mm lead spans to the larger mat. Thresholds are
size safeguards; visual inspection is still needed for every new image.

For the 29 non-header connectors among those 118, the largest manifest
envelope axis was additionally compared with the larger of the record's
length and width. All 29 were within 5%. This quick screening does not
compare the other axes or individual features and does not prove the installed
image or source record is correct.

All 118 connector mat bundles passed `mat_render_action.current()`, which
compares recorded scene and script input hashes and both image hashes. Their
README first images and web primary assets also point to their mat PNG and
preview respectively. This establishes provenance and local page selection,
not mechanical or visual correctness. The ten-pin header mat PNG is absent
from the current checkout's HEAD tree, so the local findings do not establish
what a remote website or a different checkout currently shows. The separate
project checkout's component-catalog snapshot also has no display-render
directory for that ID; it is not evidence of a stale mat image there.

The short-header records explicitly describe 2.5 mm housings and 3 mm / 6 mm
pin legs. For example, the one-position upright header's source record lists
2.54 × 2.48 mm housing dimensions and 6 mm mating pins plus 3 mm tails; its
11.54 mm overall model height is therefore not a 4.5-fold housing scale error.
The one-position right-angle long-pin record likewise lists a 2.5 mm carrier,
3 mm mating posts and 6 mm board tails. Check individual features against
the drawings before declaring either a pass for full mechanical accuracy.

The Blender measurement now reports material-role envelopes as well as the
whole part. For the one-position upright header it measured the coating at
2.54 × 2.54 × 2.54 mm and termination at 0.64 × 0.64 × 11.54 mm, with
1 mm grid spacing. This supports distinguishing its housing from its pins;
the 2.48 mm source width discrepancy still needs tolerance review. Material
roles do not necessarily isolate individual features in other models.

The installed full-size mat images for the ten-pin upright header and 28-pin
right-angle header were also inspected visually. Their housings span roughly
2.5 cm and 7 cm respectively against the labelled mat grid, consistent with
the measurements above. Perspective and elevation limit visual precision; this
is not evidence about other installed renders or every detail of these parts.

Four more JST SH side-entry models were prepared and measured in the standard
mat scene. For SM12B, SM13B, SM14B and SM15B respectively, the coating bounds
are 14, 15, 16 and 17 mm wide, each 4.25 mm deep and 2.9 mm high. These agree
with the dimensions recorded from the JST family drawing in
[the family research](DISPLAY_RENDER_JST_SH_SIDE_12_20_RESEARCH.md). Overall
envelopes include terminals and measure 14/15/16/17 × 4.95 × 2.96 mm;
the reconstructed scene grid measured 1 mm in both axes. This is a geometry
check, not a full mechanical review. The four installed full-size mat images
and thumbnails were subsequently inspected: their housing lengths are visually
consistent with the millimetre grid, within the limits of projection and
reading a raster image. The framing for SM15B is wider than for SM12B–SM14B,
so relative sizes across thumbnails must not be used as a physical comparison.
Contacts are largely hidden by the chosen view; appearance and pin visibility
remain separate review items. The installed SM12B studio close-up shows twelve
contacts inside its opening, so its contacts are present in that image and are
obscured by the higher mat camera angle. The linked close-up helps a viewer see
them; an alternative mat angle still needs evaluation before changing a render.

The reusable `mat_scale_measure.py` was exercised with the normal and extended
mat, plus a sideways radial LED. A scratch-only fault injection multiplied the
ten-pin header's import scale by ten: the measured bounds changed from
2.54 × 25.4 × 11.54 mm to 25.4 × 254 × 115.4 mm while the measured grid
remained 1 mm. This confirms the output exposes that fault when compared with
independent source dimensions; the tool does not itself perform that comparison.
The exact PowerShell procedure in the runbook was also executed end to end for
the 20-pin JST SH and the 28-pin right-angle header. It selected the normal
60-line grid and extended 120-line grid respectively and returned their
expected bounds. The JST preparation emitted an LLVM initialization warning
but exited successfully and produced the measured geometry.

## Bridge rectifier scale samples

Reconstructed these delivered parts in the mat scene and visually inspected
their full-size mat images. Each scene has 1 mm grid spacing on both axes.
The camera is orthographic: height shifts the projected location of a body
relative to the grid but does not magnify it. Measurements below are in mm.

| Part ID | Measured housing | Manufacturer drawing | Result |
| --- | --- | --- | --- |
| `electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc608` | 15.2 × 15.2 × 6.35 | 14.7–15.7 square, 5.8–6.9 high; [BR-6 review](DISPLAY_RENDER_MDD_BR6_REVIEW.md) | Pass for housing scale; whole placed envelope 15.2 × 15.2 × 25.452 including leads. |
| `electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc610` | 15.2 × 15.2 × 6.35 | Same BR-6 drawing as above | Pass for housing scale; whole placed envelope 15.2 × 15.2 × 25.452 including leads. |
| `electronic_diode_bridge_rectifier_kbpc_8_mdd_microdiode_semiconductor_kbpc1010` | 19.05 × 19.05 × 6.975 | 18.5–19.6 square, 6.35–7.60 high; [BR-8 review](DISPLAY_RENDER_MDD_BR8_REVIEW.md) | Pass for housing scale; whole placed envelope 19.05 × 19.05 × 26.077 including leads. |

The catalogue dimensions and footprints for these three parts conflict with
the manufacturer drawings as noted in the linked reviews. The scale check
uses the drawings; it does not repair the catalogue or validate all model
features. Reviewer: Codex, 2026-12-11.

After a user reported that a bridge rectifier does not look to scale on the
mat, the 114 mm overview camera was independently checked. It is orthographic;
a 15.2 mm horizontal span projects to the same image-plane length at mat level
and 25.45 mm above it (normalized displacement 0.094281, 0.071585). This is
independent of the catalogue dimensions.

## Cropped framing for bridge rectifiers and right-angle headers

The DB107 and DB107S were using 30 mm camera fields beside bridge rectifiers
with 114 mm fields. The tighter crop made the 8.3 mm DB107 body appear larger
on screen than the 15.2 mm KBPC608. Several short- and long-tail 2.54 mm
right-angle headers likewise used 20, 30 or 42 mm crops. The user confirmed
that the tighter crops shown in the left column of the comparison are the
intended views. The catalogue and renderer use those size-dependent crops.
The extended 120 mm grid provides clearance for headers over 58 mm.

The trial 1400 px DB107 and eight-position long-tail overviews had about
521 px of horizontal displacement along each visible 60 mm ruler axis. The
DB107 housing edge has about 72 px of horizontal displacement, or 8.3 mm,
against the 8.305 mm nominal in the [DB107 review](DISPLAY_RENDER_MDD_DB107_THT_REVIEW.md).
The first to last pin centre of the eight-position header has about 154 px of
horizontal displacement along the corresponding parallel axis, or 17.7–17.8 mm.
The [long-tail family specification](DISPLAY_RENDER_RIGHT_ANGLE_LONG_FAMILY.md)
calls for seven 2.54 mm intervals, or 17.78 mm. These raster measurements are
rounded to the precision of the visible features. In the restored DB107 crop,
the same edge has about 274 horizontal pixels against about 330 pixels for the
parallel 10 mm ruler interval, also about 8.3 mm. Reviewer: Codex, 2026-12-11.

The installed 40-position short-tail and 29-position long-tail renders show
about 102 mm and 74 mm of housing length against the 120 mm ruler. The source
lengths are 101.60 mm and 73.66 mm respectively. Both housings and the contacts
fit inside the extended grid. The 22- and 23-position images for both tail
lengths were also checked for visible clearance at the standard-mat cutoff.

All 69 installed right-angle header packages were freshly prepared from the
reviewed sources. Their housing lengths match the catalogue's 2.54 mm per
position, and the termination meshes match the expected pin count and 0.64 mm
contact width. Every adjacent pin centre measures 2.54 mm apart. The generic
carrier cross-section measures 2.54 mm. The source records also give a 2.50 mm
nominal plastic height, a 0.04 mm difference for tolerance review.

Restored and verified the original crop bundles for DB107, DB107S, long-tail
headers with 1–9 positions, and short-tail headers with 1–8 positions. The
nine-position short-tail header already had its original crop. Review past
deliveries against the [runbook](../DISPLAY_RENDER_TERRA_RUNBOOK.md#mat-delivery-check)
and rerender confirmed scale or clearance failures. Preserve the approved crops.

## LED record screen

### Long-leaded Zener family measurements

All ten installed `electronic_diode_zener_do_35_st_semtech_bzx55c*` variants
(13, 18, 24, 2v4, 3v6, 3v9, 6v2, 6v8, 7v5 and 9v1) were reconstructed in
the Blender mat scene. Each has a 3.6 × 1.8 mm body, 0.45 mm leads and
58.6 mm end-to-end span, with 1 mm grid spacing. The [Semtech DO-35 drawing
review](DISPLAY_RENDER_ST_SEMTECH_BZX55_REVIEW.md) specifies a maximum 3.9 mm
body length and 1.9 mm diameter, maximum 0.5 mm lead diameter, and at least
27.5 mm straight lead at each end. The chosen illustrative dimensions meet
those limits; the span covers most of the 60 mm grid because it includes
untrimmed leads. All ten installed full-size images were visually inspected
and are consistent with the grid; the other nine thumbnails were also
inspected.

All six installed `electronic_diode_zener_do_41_st_semtech_1n47*` variants
(1N4731A, 1N4732A, 1N4735A, 1N4742A, 1N4752A and 1N4753A) were also
reconstructed. Each has a 4.0 × 2.6 mm body, 0.65 mm leads and 54.8 mm
end-to-end span on a 1 mm grid. Those chosen values meet the [Semtech DO-41
drawing limits](DISPLAY_RENDER_ST_SEMTECH_1N47_REVIEW.md), including 25.4 mm
minimum straight leads. The installed 1N4731A image was visually inspected
and is consistent with the grid. The other five full-size images and their
thumbnails were also visually inspected, with no framing or scale failures
found. All 16 thumbnails were independently reproduced byte-for-byte from
their full-size PNGs using the published thumbnail settings. These checks
cover dimensions and image framing, not the accuracy of glass colour, internal
features or microscopic markings.

Five additional recent LED and diode mat packages were reconstructed and
their installed full-size mat images inspected. Each reconstructed grid has
1 mm spacing. The following are dimensional and framing checks, not complete
checks of marking, pinout or every model feature:

| Part | Measured scene dimensions and independent reference | Result |
| --- | --- | --- |
| `electronic_diode_bridge_rectifier_kbu_mdd_microdiode_semiconductor_kbu808` | Body 23.2 × 19.3 × 6.55 mm, within the [MDD drawing ranges](DISPLAY_RENDER_MDD_KBU808_REVIEW.md); 38.3 mm including leads. | Consistent with grid; illustrative details remain as recorded in the review. |
| `electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808` | Body 22 × 18.7 × 3.45 mm, within the [MDD drawing ranges](DISPLAY_RENDER_MDD_GBU808_REVIEW.md); 36.5 mm including leads. | Consistent with grid. Catalogue dimensions are placeholders, not the drawing. |
| `electronic_diode_bridge_rectifier_dbs_mdd_microdiode_semiconductor_db107s` | Body 8.15 × 6.35 × 2.6 mm, terminal span 9.95 mm, within the [MDD drawing ranges](DISPLAY_RENDER_MDD_DB107_DB107S_REVIEW.md). | Consistent with grid. |
| `electronic_led_3_mm_infrared_850nm_clear_everlight_hir204c` | Side-lying flange about 4 mm, body length 5.2 mm, overall 31.6 mm including leads; compare [Everlight drawing](DISPLAY_RENDER_EVERLIGHT_HIR204C_REVIEW.md). | Consistent with grid and side-lying orientation. |
| `electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc` | Envelope 1 × 1 × 0.8 mm, matching the [exact distributor listing](DISPLAY_RENDER_XINGLIGHT_1010_PHOTO_REVIEW.md). | Consistent with one minor grid square. Electrical orientation remains unresolved as documented in the review. |

For `electronic_led_5_mm_green`, a fresh reconstruction puts the radial LED
on its side as requested, with overall bounds 5.499 × 26.5 × 5.8 mm. The
coating envelope is 5.499 × 8.5 × 5.8 mm, including the flange, and the grid
is 1 mm in both directions. The model's cylindrical lens is 4.95 mm in
diameter, consistent with the generic 5 mm package designation; the full
26.5 mm span includes the leads. The installed mat image was inspected and
shows the side-lying lens and leads on the grid. This check does not verify
the simplified internal features or establish the precise lead lengths for
every possible generic 5 mm LED.

Additional radial LED samples were reconstructed in the mat scene and their
installed full-size mat images visually inspected. The grid spacing measured
1 mm in both directions, and each model lies on its side:

| Part | Placed envelope (mm) | Dimensional check |
| --- | --- | --- |
| `electronic_led_3_mm` | 3.420 × 23.2 × 3.800 | The 5.2 mm body length and 3.8 mm flange match the [generic reference](DISPLAY_RENDER_GENERIC_3MM_RED_CLEAR_RESEARCH.md); overall length includes the 18 mm longer lead. |
| `electronic_led_5_mm` | 5.499 × 26.5 × 5.8 | The 8.5 mm body length and 5.8 mm flange match the [generic reference](DISPLAY_RENDER_GENERIC_5MM_RED_CLEAR_RESEARCH.md); overall length includes the 18 mm longer lead. |
| `electronic_led_10_mm` | 10.5 × 18.5 × 10.999 | The 13.5 mm body length and approximately 11 mm flange agree with the [recorded KiCad model dimensions](DISPLAY_RENDER_10MM_RADIAL_LED_RESEARCH.md). Its equal 5 mm leads are shortened in the source model; they do not represent the reference part's untrimmed lead lengths. |

These are sample checks, not certification of every radial LED variant. The
envelope widths include the flange and its flat, not just the lens diameter.

The separate provisional intake pipeline was checked as well: its renderer
uses STEP mesh coordinates directly in millimetres after the recorded placement
and uses the same mat scene and camera selection. One installed intake mat was
found: WS2812B-Mini-V6. Its recorded envelope is 3.68 × 3.46 × 1.9 mm and its
finished image was inspected against the grid. The source record cites 3.46 mm
for one body direction and 1.9 mm maximum height; the other body direction is
not dimensioned in that drawing, and the envelope includes terminals. A fresh
STEP tessellation followed by the recorded placement independently reproduced
the 3.68 × 3.46 × 1.9 mm envelope across 2,522 vertices; this does not prove
every model feature. The part is
explicitly provisional and the source record notes that its blue aperture
differs from the reference photo.

The installed KENTO KT-0603R mat image was inspected and its package was
reconstructed in Blender. The measured envelope is 1.6 × 0.8 × 0.6 mm against
the 1 mm grid, consistent with the dimensions attributed to the KENTO drawing
in its render manifest. The image visually spans about 1.6 minor grid squares
along its length. This checks one named LED, not the full LED population.
The separately measured generic 0603 red studio model is 1.6 × 0.8 × 1.1 mm;
it has no installed mat, and none was added during this inspection.

Compared 132 LED manifest envelopes against their records' larger length or
width, flagging envelopes over 1.5 times that dimension. The 54 radial LED
flags include legs in the model envelope while the source dimensions describe
the lens; they are not by themselves evidence of an incorrect scale. The one
other flag, `electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e`,
has a documented source conflict: the catalogue says 3.5 × 3.5 mm, while the
linked manufacturer drawing specifies a 3.2 × 2.8 mm body and 5.88 mm lead
span. See [the recovered evidence](DISPLAY_RENDER_OPSCO_SK6812_RECOVERED_EVIDENCE.md).
Hold that identity discrepancy for intake reconciliation; do not scale the
illustration to 3.5 mm without resolving it. The remaining 77 did not exceed
the coarse threshold, which is not a complete dimensional or image audit.

## Unrendered terminal-block candidate

The earlier [4UCON 1406 research](DISPLAY_RENDER_4UCON_1406_RESEARCH.md)
identifies a four-position connector whose proposed Phoenix model is too deep
and tall for the 4UCON drawing. The target has no installed display render or
mat, so it is not an example of a bad delivered mat. Keep it on hold until a
matching model is sourced or constructed; do not uniformly shrink the
different manufacturer's housing to approximate the drawing.

## Additional near-grid connector sample — 2026-12-11

`electronic_connector_jst_xh_2_5_mm_pitch_through_hole_20_pin_jst_b20b_xh_a` was selected because its 52.4 mm housing nearly spans the 60 mm grid. The independent JST drawing cited in [the family research](DISPLAY_RENDER_JST_XH_VERTICAL_12_20_RESEARCH.md) specifies 52.4 × 5.75 × 7 mm housing, 3.4 mm tails and 2.5 mm pitch. Fresh placed-scene measurement returned `placed_bounds_mm [52.4, 5.75, 10.4]`, `coating [52.4, 5.75, 7.0]`, `termination [48.14, 0.94, 9.9]`, and 60 lines at 1 mm in both axes. In the 1400 px PNG the housing's long edge spans approximately 455 horizontal pixels versus 521 pixels for the parallel 60 mm ruler, or approximately 52.4 mm. The full mat, both labelled axes, grid and branding remain visible without overlap; the full-size PNG and installed thumbnail were inspected. Scale and framing pass; no correction was needed. Reviewer: Codex, 2026-12-11. This sample does not certify all connector details or other parts.

`electronic_led_10_mm_blue` was selected because the long leads span much of the grid. The [MEIHUA drawing review](DISPLAY_RENDER_GENERIC_10MM_YELLOW_CLEAR_RESEARCH.md) compares this blue example's geometry with the same 10 mm lens, 11 mm flange, 13.5 mm body, 2.54 mm lead spacing and 0.5 mm leads; factory leads are at least 25.4 mm. Fresh placement measurement returned `[11.0, 40.4, 10.99783]` mm overall, coating `[11.0, 13.5, 10.99783]`, termination `[3.04, 30.9, 0.5]`, with 1 mm grid spacing on both axes. In the PNG, the end-to-end span along the parallel grid axis is approximately 350 horizontal pixels against approximately 521 pixels for 60 mm, or 40.3 mm, consistent with the 40.4 mm scene envelope. The whole 60 mm mat and both rulers, branding and side-lying LED fit without overlap. Full PNG and thumbnail inspected; scale and framing pass. The body diameter is independently supported by the drawing; precise internal features remain illustrative. Reviewer: Codex, 2026-12-11.

## Restored tight-crop checks — 2026-12-11

After restoration of the approved tight crop, the following installed 1400 px PNGs and thumbnails were inspected. Pixel comparisons use horizontal displacements of parallel projected features and labelled 10 mm ruler intervals; endpoint readings are approximate to a few pixels.

- `electronic_diode_bridge_rectifier_db_mdd_microdiode_semiconductor_db107`: the long top housing edge runs from approximately x=459 to x=732, or 273 px; the parallel 0–1 cm ruler interval spans approximately 330 px. The ratio gives 273/330 × 10 = 8.27 mm, consistent with the 8.305 mm model housing and the [MDD drawing review](DISPLAY_RENDER_MDD_DB107_THT_REVIEW.md). The previously reconstructed model bounds and 1 mm grid checks are documented above. The package and protruding visible leads fit within the crop with clearance; the rear lead is occluded by the body from this view. Both labelled axes and their grid subdivisions are visible. Scale and framing pass; no rerender.
- `electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_long_pin_8_pin`: the first and eighth mating-pin ends are approximately x=428 and x=849, a 421 px separation along the row; the parallel 0–1 cm ruler interval spans approximately 235 px. The ratio gives 421/235 × 10 = 17.91 mm, consistent within raster endpoint reading uncertainty with seven 2.54 mm intervals, or 17.78 mm. The [family source](DISPLAY_RENDER_RIGHT_ANGLE_LONG_FAMILY.md) specifies 2.54 mm pitch and the earlier package audit above measured all eight contacts and a 20.32 mm carrier. Eight positions fit inside the crop with clearance, and both labelled axes and subdivisions are visible. Scale and framing pass; no rerender.

## Near-edge check for 22-position headers

The two installed 22-position right-angle headers have 55.88 mm housings in their part records and measured geometry. This covers 93% of the standard 60 mm grid, so both full PNGs and thumbnails were checked with the 114 mm camera field. The longer visible housing edges measure approximately 604 px for the long-tail header and 610 px for the short-tail header against about 544 px for the parallel 0–5 cm ruler. These give about 55.5 and 56.0 mm, respectively, consistent with the expected 55.88 mm at image measurement precision. Both parts clear the ruler and branding. The scene measurements above verify 1 mm grid spacing. Reviewer: Codex, 2026-12-11.

## Long-tail right-angle headers, 33–40 positions

The approved 33-position view uses a 120 mm grid and a 205 mm orthographic camera field. The 34–40-position headers use the same framing. Each placed scene was checked for 1 mm grid spacing on both axes, 2.54 mm contact pitch, contact count and housing length. The raster check compares the long housing edge with the parallel, labelled 120 mm ruler. Each published PNG and WebP was reviewed for clearance around the package, rulers and branding.

| Positions | Nominal housing (mm) | Housing measured in PNG (mm) |
| --- | ---: | ---: |
| 33 | 83.82 | 83.85 |
| 34 | 86.36 | 86.63 |
| 35 | 88.90 | 88.81 |
| 36 | 91.44 | 91.16 |
| 37 | 93.98 | 93.86 |
| 38 | 96.52 | 96.34 |
| 39 | 99.06 | 99.05 |
| 40 | 101.60 | 101.66 |

Nominal dimensions come from the exact part records cited by the [long-tail family review](DISPLAY_RENDER_RIGHT_ANGLE_LONG_FAMILY.md). The 40-position result uses housing and ruler distances of 615.40 and 726.42 px. Reviewer: Codex, 2026-12-11.

## JST PH top-entry surface-mount headers

The drawing-based illustrations preserve the exact 2 mm pitch, housing width and molded circuit-one indication. The placed scenes have a 60 mm grid with 1 mm subdivisions on both axes. In the tight crop, compare the housing's long edge with the parallel 0–1 cm interval. The whole connector, both rulers and the pin-one recess are visible in the PNG and thumbnail.

| Positions | Drawing housing (mm) | Housing measured in PNG (mm) |
| --- | ---: | ---: |
| 2 | 7.95 | 7.96 |
| 3 | 9.95 | 9.97 |
| 4 | 11.95 | 11.98 |
| 5 | 13.95 | 13.97 |
| 6 | 15.95 | 15.98 |
| 7 | 17.95 | 17.95 |
| 8 | 19.95 | 19.98 |
| 9 | 21.95 | 21.98 |
| 10 | 23.95 | 23.97 |
| 11 | 25.95 | 26.04 |
| 12 | 27.95 | 28.00 |
| 13 | 29.95 | 29.97 |
| 14 | 31.95 | 32.00 |
| 15 | 33.95 | 34.01 |
| 16 | 35.95 | 35.93 |

The six-position housing passes with a narrow gap to the left ruler. The nine-position test crossed that ruler at the default 42 mm camera placement. The wider top-entry models now use the approved camera angle with the housing at least 1.5 mm inside the ruler axes. The nine-position test fits at 42 mm and the sixteen-position test fits at 62 mm. Both previews keep the whole part and the ruler corner in view. Compare each final PNG with its parallel ruler interval before marking the part delivered. The model dimensions and 1 mm grid spacing stay fixed as the camera field changes. [JST 2–6 drawing and KiCad evidence](DISPLAY_RENDER_JST_PH_SMT_VERTICAL_2_6_RESEARCH.md) · [JST 7–16 drawing and KiCad evidence](DISPLAY_RENDER_JST_PH_SMT_VERTICAL_7_16_RESEARCH.md). Reviewer: Codex, 2026-12-11.

## JST PH side-entry surface-mount headers

The drawing gives a 7.90 mm housing width, 6.00 mm housing depth, 8.60 mm depth including solder feet and 5.50 mm height for the two-position S2B-PH-SM4-TB. All four dimensions were confirmed after placement in Blender, together with 1 mm grid spacing along both axes. The front housing edge measured 327.42 px over a 413.81 px parallel 10 mm ruler interval, giving 7.91 mm in the delivered PNG. Each size shows the full housing, circuit-one recess and mat rulers in the approved tight crop. [JST side-entry drawing and KiCad evidence](DISPLAY_RENDER_JST_PH_SMT_SIDE_ENTRY_RESEARCH.md). Reviewer: Codex, 2026-12-11.

| Positions | Drawing housing (mm) | Housing measured in PNG (mm) |
| --- | ---: | ---: |
| 2 | 7.90 | 7.91 |
| 3 | 9.90 | 9.93 |
| 4 | 11.90 | 11.90 |
| 5 | 13.90 | 13.90 |
| 6 | 15.90 | 15.92 |
| 7 | 17.90 | 17.90 |
| 8 | 19.90 | 19.91 |

The 9- and 11-position mat pilots use a wider orthographic field at the approved angle. Each keeps the longer housing and both 0–2 cm labels in view with clearance from the ruler axes. The grid stays at 1 mm on both axes.

## 4UCON 1406 terminal blocks

The 8-position mat pilot uses a wider orthographic field with clearance around the entire housing. Measure the nominal housing edge, excluding the end tabs, against a parallel ruler interval in each final PNG. The separate overall measurement includes the tabs. [4UCON 1406 drawing evidence](DISPLAY_RENDER_4UCON_1406_RESEARCH.md).

The delivered 4-position 17570 render uses the 42 mm field. Blender confirmed a 21.00 × 7.60 × 10.00 mm housing including the end tabs and 13.50 mm total height including the leads. The 593.62 px housing edge over a parallel 592.22 px ruler interval of 20 mm gives 20.05 mm for the housing without the tabs. Both grid axes measured 1 mm. Reviewer: Codex, 2026-12-11.

The delivered 5-position 19935 render uses a 48 mm field. Blender confirmed a 26.00 × 7.60 × 10.00 mm housing with the end tabs and 13.50 mm total height with the leads. The housing edge excluding the tabs measures 24.95 mm in the PNG against 25.00 mm in the drawing. Both axes retained 1 mm spacing. Reviewer: Codex, 2026-12-11.

The delivered 6-position 17581 render uses a 52 mm field. Blender confirmed a 31.00 × 7.60 × 10.00 mm housing with the end tabs and 13.50 mm total height with the leads. The 715.02 px housing edge over a parallel 477.41 px ruler interval of 20 mm measures 29.95 mm in the PNG against 30.00 mm in the drawing. Both axes retained 1 mm spacing. Reviewer: Codex, 2026-12-11.

The 4UCON drawing endpoint timed out for 19866, 20018 and 17584–17588 on 2026-12-11. The same endpoint timed out for the separate 3.5 mm green variants 19696, 19697 and 19704–19706. Confirm the exact manufacturer evidence before extending either family.

## Keyed IDC box headers

The C5661 ten-position, 2 mm pitch model passed placement at 17.30 × 5.50 × 8.50 mm with the 5.70 mm high housing. Its full mat PNG shows the ten gold-coloured contacts, key and circuit-one triangle. The 467.60 px housing edge over a parallel 540.21 px ruler interval of 20 mm gives 17.31 mm. Both grid axes measured 1 mm in the 46 mm field. [IDC drawing evidence](DISPLAY_RENDER_IDC_BOX_HEADER_DRAWINGS.md). Reviewer: Codex, 2026-12-12.
