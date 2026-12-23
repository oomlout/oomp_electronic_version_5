def main(**kwargs):
    extras_dict = kwargs.get("extras_dict", {})

    # Apply explicitly promoted browser-reviewed JLC identities (manufacturer,
    # MPN, LCSC code) to the sensor family, matching the other families'
    # reviewed-choice enrichment.
    from working_oomp_populate_jlc import apply_reviewed_jlc_choices
    apply_reviewed_jlc_choices(extras_dict, family="sensor")

    # Siemens BPW 34 FS drawing (1998-08-27, p. 2): body maximum,
    # excluding the formed leads. The catalogue default was 10 x 5 mm.
    key = "electronic_photodiode_surface_mount_3_7_x_4_5_mm_osram_opto_semiconductors_bpw34fs"
    if key in extras_dict:
        extras_dict[key]["dimensions_mm"] = {"length": 4.5, "width": 4.0, "height": 1.2}

    # Broadcom AV02-4191EN, pp. 1 and 35: APDS-9960 nominal body.
    key = "electronic_sensor_apds_9960_broadcom_apds_9960"
    if key in extras_dict:
        extras_dict[key]["dimensions_mm"] = {"length": 3.94, "width": 2.36, "height": 1.35}
