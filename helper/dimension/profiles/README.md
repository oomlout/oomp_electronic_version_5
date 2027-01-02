# Measured drawings for OOMP components

A [Profile](model.py) records distances in part space in millimetres. [paper.py](paper.py) projects the same geometry onto the focused view and OOBB A4 sheet. The KiCad front view uses its own origin with +X right and +Y down. Keep its lands, copper, drills and pin schedule separate from the body. A drawing never releases a CAD hold.

## Review a 0603

Run from the repository root. The preview script uses the installed project dependencies plus Inkscape, PyMuPDF and psutil. Start with the first six IDs in [the allowlist](../../../config/drawing_samples.json). Tag 01a means the first entry in group 1. The five specified resistor pilots are the only exception to the four-sample ceiling.

```powershell
python -B -X utf8 tools/review_dimension_samples.py --check 01a 01b 01c 01d 01e 02a
python -B -X utf8 tools/review_dimension_samples.py 01a 01b 01c 01d 01e 02a
python -B -X utf8 tools/check_dimension_proofs.py 01a 01b 01c 01d 01e 02a
```

Open `tmp/ranked_work/review/01a/<id>/data/drawings/a4.pdf` at actual size, the adjacent `dimensions.svg`, and both label sizes in `01a`. Compare the plan, elevation, underside, arrows and physical scale against the cited pages. Check the PDF text, code clearance, alignment, orientation, high contrast and assembly restrictions. The checker measures SVG arrow tips, text boxes, PDF margins, artwork hashes and label content. Inspect graphics visually too. Review one new construction at a time. Additional tags need the six pilots on disk. Never pass a wildcard or expand to a whole family. `--layout` on the checker measures the proposed vectors without exporting.

```python
from tools.review_dimension_samples import inspect, allowlist
part, profile, words, code = inspect("01a", allowlist()["01a"])
assert (words, code) == ("obvious soft minimum domain", "5YJ0QX")
assert (profile.length, profile.width, profile.height) == (1.60, 0.80, 0.45)
assert profile.sources["series"]["measurements"]["top_end"]["nom"] == 0.30
```

## Input and resolution

| Field | Required interpretation |
|---|---|
| `id`, `taxonomy_2` … `taxonomy_9` | The full ID and relevant taxonomy route to one family. Preserve leading zeroes in case codes. |
| `manufacturer`, `part_number_manufacturer` | Exact maker, complete order and suffix or a reviewed full-match expression. A reference part without an order needs an explicit source-specific branch. |
| `diagram_geometry_unverified` | Stop mechanical output. Keep this flag until the source and assembly are reviewed. |
| `dimensions_mm`, `drawing_handoff`, `dimension_reference` | Physical axes, mounting datum, source file, revision, page and limits. Missing fields stay absent. Defaults 10 × 5 and display 80 × 36 have no evidentiary value. Never use `model_height` for a measurement. |
| `pins`, contact count, entry and finish | Check the actual variant before sharing a profile. The centre span of N adjacent contacts is (N − 1) × pitch. Never use a pitch to infer the body. |
| `measurements` | Rule fields `min`, `nom`, `max` are independent. Keep top and underside ends separate. Label maximum-only projections MAX and reference spans REF. Cite the source of any marking for the exact order. |
| `bip_39_4_word_space` or `bip_39_4_word_array` | Four BIP39 words in order, validated by `helper.label.layout.drawing_identity`. Both forms must agree when present. |
| `md5_6_alpha_upper` | Six uppercase MD5 Alpha characters. Validate the stored digest and alias when available. Only a matching historic IC alias and verified digest can recover the canonical printable field in memory. Report missing/conflicting inputs. Never copy a raw hexadecimal prefix, pad, shorten or edit stored IDs. |

[resolve](__init__.py) distinguishes unsupported variants from conflicts. A conflict suppresses the engineering body views. Unmatched intake items retain the existing supported envelope path. A matching [explicit review](../../../config/reviewed_drawing_dimensions.yaml) takes precedence for older components. Compare with the exact source before changing a review.

The [classic selector](../classic.py) can draw nominal reference envelopes for other electronic components. Keep this fallback separate from supplier profiles. Never add nominal data to a review to make a part pass. [Classic drawing paths and tests](../../../kicad_agents/ENGINEERING_DRAWINGS.md#classic-electronic-parts) explain the build order, compatibility copies and evidence holds.

## Family map and example tags

| Rank | Family | Example | Evidence and expected detail |
|---:|---|---|---|
| 1 | Chip resistors | 01a–e | UNI-ROYAL, RALEC, YAGEO, Vishay. Check separate ends, underside and thickness limits. |
| 2 | Chip capacitors | 02a–d | YAGEO, KEMET and [MLCC tables](MLCC.md). Show end limits without coating or resistor marks. |
| 3 | Beads and chip inductors | 03a–c | Murata BLM18, TDK MLZ2012 and Sunlord SDWL-C. Separate maximum cases and typical contacts. |
| 4 | Arrays | 04a–b | YC164 and W3A45A. Check eight terminals and inner vs outer widths. |
| 5 | Axial resistors | 05a–b | CFR and SQP. Straight leads, body length, derived overall length and formed pitch separate. |
| 6 | Headers | 06a–b | Samtec dual row and long single row. Keep seat and row spacing distinct. |
| 7 | SOIC and related | 07a–b | Two bank top and seated side, mould vs lead span. |
| 8 | JST board | 08a–b | PH top and side entries. Mechanical depth differs from F.Fab. |
| 9 | Terminal blocks | 09a–b | Long and short rows. Check contact span and body margins. |
| 10 | Tantalum | 10a–b | TAJA and T491B. Underside with anode left. Omit unknown end lengths. |
| 11 | SOT, TSOT, SC | 11a–b | Asymmetric lead groups and height limits. |
| 12 | Diodes and bridges | 12a–b | Check cathode orientation, width and terminal envelope. |
| 13 | DIP | 13a–c | Dual rows or sourced maximum body. Keep pitch, seated height and lead spread distinct. |
| 14 | LED | 14a–b | Round Everlight envelope or Lumileds window. Omit unmeasured lens radii. |
| 15 | Radial and can | 15a–b | Nichicon round base or KEMET ceramic maxima. Lead pitch and diameter separate. |
| 16 | TO and power | 16a–b | Tab and mounting-hole datums. |
| 17 | Quad gull-wing | 17a–b | Four banks and measured pitch. |
| 18 | Leadless and grids | 18a–b | Bottom contact pattern. No inferred missing balls. |
| 19 | Housings and crimps | 19a–b | Cavity centres vs contact geometry. No footprint for loose accessories. |
| 20 | Crystals and oscillators | 20a–b | Underside electrodes or straight leads. |
| 21 | Other connectors | 21a–c | DC jack face, closed FPC and micro USB shell before flare. |
| 22 | Controls and relays | 22a–b | Check mounting and actuator datums. |
| 23 | Modules and sensors | 23a–c | Check face, outline and mounting limits. No unsupported pin mapping. |
| 24 | Special semiconductor | 24a–b | Optical receiver or wafer package. |
| 25 | Magnetics and protection | 25a–b | Verify body and terminations by construction. |
| 26 | Other electrical and mechanical | 26a–b | Sound port or threaded standoff. |

Read [connector evidence](CONNECTORS.md), [semiconductor evidence](SEMICONDUCTORS.md), [instrument evidence](INSTRUMENTS.md) and [MLCC exclusions](MLCC.md). For groups 1–5, 10, 14 and 15 use [passives.py](passives.py), [chip rules](../../../config/drawing_chip_series.yaml) and [MLCC rules](../../../config/drawing_mlcc_series.yaml). Each non-series passive branch identifies the saved manufacturer page or figure in `reference`. Locate it under `config/zcode_part_details/<id>/datsheet.pdf` or `parts_source/<id>/datasheet.pdf`, following the shared source pointer where applicable. [Alternate fields](alternates.py) require the exact documented projection, case and values. A different order, rating or package needs independent evidence.

## Extend one rule

1. Read the order page and mechanical table, including notes. Record variant exceptions, units and revision. Check the full span, axes and pitch against the definition. Copy the evidence reference into the rule.
2. Use a full-order match for chips and override a series with an exact exception only when justified. Duplicate matches are errors. In Python, create one `Profile`, add part-space rectangles, circles or lines, and set `span` for one inner dimension. A side view requires measured height. Label every limit or derived span. Use up to five short table rows. Geometry is checked against the measured envelope.
3. Extend `tests/test_profiles_*.py` with a passing and rejected order, missing measurements, limits and held geometry. Verify the resolution and source in `manifest.json`. An evidence-only change also invalidates the cache.
4. With the frozen inventory available, `python -B -X utf8 tools/audit_dimension_profiles.py` writes projections to `tmp/ranked_work/review`. `projection.csv` predicts changes, `suspect.csv` lists defaults and `missing.csv` lists absent drawings. These reports neither generate output for catalogue parts nor verify present-day CAD. Refresh the inventory after any rollout.
5. Run the allowlisted proofs above. After approval follow [the one-part build procedure](../../../kicad_agents/ENGINEERING_DRAWINGS.md). Keep rollout, navigation, library packaging and Git sync under the operator’s control.
