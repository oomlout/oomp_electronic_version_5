import working_oomp_populate

def main(**kwargs):
    extras = kwargs.get("extras", [])
    extras_dict = {}
    for extra in extras:
        oomp_id =  working_oomp_populate.build_oomp_id(extra)
        extras_dict[oomp_id] = extra

    import working_oomp_populate_connector_extra
    working_oomp_populate_connector_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_capacitor_extra
    working_oomp_populate_capacitor_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_diode_extra
    working_oomp_populate_diode_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_transistor_extra
    working_oomp_populate_transistor_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_ic_extra
    working_oomp_populate_ic_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_switch_extra
    working_oomp_populate_switch_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_ferrite_bead_extra
    working_oomp_populate_ferrite_bead_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_resistor_extra
    working_oomp_populate_resistor_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_resistor_array_extra
    working_oomp_populate_resistor_array_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_led_extra
    working_oomp_populate_led_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_crystal_extra
    working_oomp_populate_crystal_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_display_extra
    working_oomp_populate_display_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_inductor_extra
    working_oomp_populate_inductor_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_fuse_extra
    working_oomp_populate_fuse_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_sensor_extra
    working_oomp_populate_sensor_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_relay_extra
    working_oomp_populate_relay_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_heatsink_extra
    working_oomp_populate_heatsink_extra.main(extras_dict=extras_dict)
    import working_oomp_populate_unmatched_extra
    working_oomp_populate_unmatched_extra.main(extras_dict=extras_dict)

    ######add notes here
    current = "warehouse_storage_kallax_front_room_location_d_column_3_row"
    if False:
        extras_dict[current]["content_taxonomy_1"] = "three_d_print"
        extras_dict[current]["content_taxonomy_2"] = "filament"
        extras_dict[current]["content_taxonomy_3"] = "empty_spool"
        extras_dict[current]["content_id"] = "three_d_print_filament_empty_spool"
    import working_oomp_populate_lcsc_extra
    working_oomp_populate_lcsc_extra.main(extras_dict=extras_dict)
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    apply_reviewed_masters(extras_dict)
    from working_oomp_populate_display_render import apply_extras as apply_display_renders
    apply_display_renders(extras_dict)
    from working_oomp_populate_reviewed import apply_reviews
    apply_reviews(extras_dict)
