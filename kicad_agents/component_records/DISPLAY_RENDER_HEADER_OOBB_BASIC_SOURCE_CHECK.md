# OOBB basic header source checks

The five exact records below were checked on 2026-12-03. Each record's retained and removed lists agree with its model provenance, connector count and nominal dimensions. Each generated datasheet matches the family drawing SHA-256 `68ed67cc43fa488827e50a944b13b6c45f0f91fb9fdbbd92586e278e0bf2869c`. The family drawing supports the stock geometry, not the OOBB-specific removed contacts. `display_model_long_header.build` also passed for every STEP against its exact retained map, checking solid counts, spacing and bounds. Previews, final renders and catalogue pages remain to be individually reviewed.

- `electronic_connector_header_oobb_2_54_mm_pitch_basic_6_position_3_contact`: retained [3, 4, 5], STEP `8042230a28e6412be6e041ca73efd39c32726e9496ea9b81b40dfd57ac47795d`.
- `electronic_connector_header_oobb_2_54_mm_pitch_i2c_7_position_4_contact`: retained [3, 4, 5, 6], STEP `b1377d0c737b90ca3c2d59f1ff62a5630c70962e11cb5f29e4d54261fabd84cc`.
- `electronic_connector_header_oobb_2_54_mm_pitch_motor_4_position_2_contact`: retained [2, 3], STEP `841c7d69a118593a93ef430a726c8df192bc7d9099cce2377486000864721ba3`.
- `electronic_connector_header_oobb_2_54_mm_pitch_motor_stepper_6_position_4_contact`: retained [2, 3, 4, 5], STEP `420ffc39e6e98e3364879bb53cfe815a3d4b2755bc419adf95edc6027f6b9b85`.
- `electronic_connector_header_oobb_2_54_mm_pitch_power_5_position_2_contact`: retained [3, 4], STEP `6485fc223ea4589e1e24d647f2a93ff1a9da3c23d34604c3ff95051a61f59730`.

The existing illustrations and provenance are reviewed separately in `DISPLAY_RENDER_HEADER_OOBB_BASIC_REVIEW.md`; preserve them when publishing studio images. Exact stock, finish, grooves and tip details remain illustrative.
