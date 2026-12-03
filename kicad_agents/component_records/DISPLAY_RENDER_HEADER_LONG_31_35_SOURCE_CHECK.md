# Long header 31–35 source record checks

The generic long-header records below were checked on 2026-12-03. Each retained map includes every contact, dimensions match 2.54 mm pitch with the 2.5 × 15 mm section, and the generated family drawing matches SHA-256 `68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c`. The 33-position record stores the nominal 83.82 mm length as `83.82000000000001`; use a numerical tolerance, not exact floating-point dictionary equality. These are record and file-hash checks only; each STEP solid geometry must pass `display_model_long_header.build` against its exact map before reviewed queues are prepared.

- `electronic_connector_header_long_2_54_mm_pitch_through_hole_31_pin`: STEP `ed92753dbbd51f20d56d2b792927179ae626a2a529d02493a7daec48ac6e4ed5`.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_32_pin`: STEP `fb3a29483c3f90b8f2b5a07a16b1c854f4db2880f0a0f2c83523cae92d9e9311`.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_33_pin`: STEP `fd8def91b2862997009a56c2a3d15254e8c8c300b6cdfea8e6a1090f8c9836c6`.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_34_pin`: STEP `da6a1cea1d47d6d994eeccd7c36e97502505cb3eae8dd26344bbc1435adf3409`.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_35_pin`: STEP `18aa37e136bacf840e1a2f1457c8ba52a0cc950b58bbc7f809ae948b8497b402`.

The earlier illustrations were reviewed in `DISPLAY_RENDER_HEADER_LONG_31_35_REVIEW.md`; preserve them with provenance. The family drawing does not establish the exact manufacturer or finish, and grooves and bevels remain illustrative.

The final model adapter was subsequently checked against all five exact STEP files: solid counts, bounds, 2.54 mm pitch and retained contact positions passed for 31, 32, 33, 34 and 35. The displayed STEP hashes above identify the checked inputs. This does not establish an exact manufacturer or contact plating.
