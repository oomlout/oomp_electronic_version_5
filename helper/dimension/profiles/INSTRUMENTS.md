# Measured instrument, module and hardware drawings

[The instrument profiles](instruments.py) implement ranked groups 20, 22, 23, 25 and 26. They route on the group, manufacturer, complete manufacturer order, family and subtype. Only the orders in the table have detailed profiles here. Similar case names, lead counts and component values confer no approval.

## Evidence and drawing boundaries

For each PDF use `parts/<id>/data/datasheet.pdf` relative to this repository. Page numbers count from the first PDF page. The full part IDs for the ten review records are in `tmp/ranked_work/instruments.json`.

| Group | Manufacturer and order | Local evidence | Interpretation |
|---|---|---|---|
| 20 | Murata Electronics CSTCE12M0G52-R0 | Product sheet p. 1 | Three underside electrodes in 3, 2, 1 order. Centre is ground. Use the 0.40 terminal width separately from board lands. |
| 20 | Abracon AB26T-32.768KHZ | AB26T revision 06.29.10 p. 1 | Lead end view and straight leads. The 6.20 maximum can and 6.00 minimum leads give separate limits. No absolute total is specified. Exclude formed and trimmed display dimensions. |
| 22 | Bourns PEC11R-4215F-S0024 | PEC11R revision 11/16 p. 2 | Above-seat body and F shaft. The 15 shaft projection includes the 5 bushing. Flat 4.50 ±0.05 across, 7 long. The drawing rotates the shaft to show its flat. Exclude terminals, travel, PCB fit and panel cutout. |
| 22 | Adafruit 5001 | [Original ANO drawing](../../../queue/601_1100/evidence/721/pinout.jpg) and [provenance](../../../queue/601_1100/evidence/721/pinout.json) | Wheel, flange, centre button, overall body and lead length. The drawing calls out eight plated holes, the pin guide lists nine contacts. Keep that issue separate from body geometry. |
| 23 | BetLux BL-M15B883UHR-11 | BL-M15X883 p. 3 | Ø3.70 light apertures in an 8 × 8 grid on 4.70 centres. Leads project onto the same positions in elevation. Show the seat envelope without inventing foot shapes. |
| 23 | Raspberry Pi SC0918 | Pico W Rev3 pp. 7, 12 figures 3 and 7 | USB at top. Use the board upper-left as origin, +X right and +Y down. All four combinations of X 4.80 or 16.20 and Y 2.00 or 49.00 are mounting holes. The dashed area is antenna clearance. Exclude the USB overhang from PCB length and exclude components from PCB thickness. |
| 25 | Littelfuse RXEF025 | RXEF 2018-10-22 pp. 4–5, figures 2, 4 and 5 | Maximum above-seat envelope only. Pitch range 4.30–5.80. The chosen 5.08 footprint pitch does not determine a nominal lead pitch. |
| 25 | TDK VLS5045EX-1R0N | VLS5045EX 20230111 p. 4 | Underside electrodes. Separation 2.40 is derived from nominal dimensions and shown as reference. Height is a maximum. |
| 26 | CUI Inc. CEM-1203(42) | 2006-08-11 p. 2 | Port facing up, rotated for elevation with the positive terminal on the right. Include terminal and general tolerances. |
| 26 | Würth Elektronik 9774015151R | WA-SMSI p. 1 section A-A | Ø3.50 pilot below the body. M2.5 is a thread designation. Keep the Ø3.70 host hole, land and stencil out of the component drawing. |

## Extending a profile

1. Confirm the order and revision against the stored PDF or manufacturer image. Check alternate forms, tolerances and the drawing’s view direction.
2. Enter only verified mechanical fields in the part's `dimensions_mm`. Keep `diagram_geometry_unverified` if any required geometry is on hold.
3. Add a separate `_RULES` key for the reviewed variant, including a snapshot of every dimension the factory uses. Check the factory’s captions, derived spans, fixed detail and limits before reusing it. Document specific exceptions here.
4. Call `resolve(part)` in memory. Missing measurements or unreviewed variants get no instrument profile. A conflicting measurement raises `ValueError` to prompt another source check. Changes to artwork, board drilling or copper dimensions must never change the part geometry.
5. Add positive and negative fixtures to [the profile tests](../../../tests/test_profiles_instruments.py). Run `python -B -m pytest -q tests/test_profiles_instruments.py`. Inspect both views and both label sizes using the explicit review allowlist. Keep production artwork intact.

For a read-only example, this snippet checks absolute hole coordinates without generating drawings.

```python
from pathlib import Path
import yaml
from helper.dimension.profiles import resolve

uid = "electronic_module_microcontroller_rp2040_raspberry_pi_sc0918"
part = yaml.safe_load((Path("parts_source") / uid / "working.yaml").read_bytes())
profile = resolve(part)
assert (profile.length, profile.width, profile.height) == (21, 51, 1)
print(dict(profile.rows))
```

## Drawing identity

Call `helper.label.layout.drawing_identity(part)` on the complete part record for the four-word BIP39 phrase and the six-character uppercase MD5 Alpha code. Source-only geometry is sufficient for the example above. A drawing or label additionally requires the stored identity fields. New records need `bip_39_4_word_space` or a four-entry `bip_39_4_word_array`, plus `md5_6_alpha_upper`. If both phrase representations exist they must agree.

The 10 kΩ 0603 example reads **obvious soft minimum domain** and **5YJ0QX**. Keep the whole phrase, fit the font to the available width and flag conflicting records. Preserve dedicated historical lookup assets. The [A4 proof guide](../../a4_review/README.md) describes older IC aliases. Never substitute the hexadecimal prefix, shorten the phrase or pad a code.
