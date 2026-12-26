"""Human-editable official KiCad master selections. No package geometry guesses.

Exact part overrides can set kicad.symbol, kicad.machine_solder and
kicad.hand_solder in any family's populate-extra file. Empty entries are
reported, not replaced with invented symbols or expanded pads.
"""


from component_taxonomy import package_token
from working_oomp_populate_kicad_decisions import apply_decision, decision_for


def add_kicad_details(part):
    if part.get('taxonomy_1') not in ['electronic', 'mechanical']:
        return
    selections = {'symbol': '', 'machine_solder': '', 'hand_solder': ''}
    kind = part.get('taxonomy_2', '')
    size = package_token(part)
    sizes = [
        ['0201', '0603'], ['0402', '1005'], ['0603', '1608'],
        ['0805', '2012'], ['1206', '3216'], ['1210', '3225'], ['2512', '6332'],
    ]
    families = [
        ['resistor', 'Device:R_Small', 'Resistor_SMD', 'R'],
        ['capacitor', 'Device:C_Small', 'Capacitor_SMD', 'C'],
        ['ferrite_bead', 'Device:FerriteBead_Small', 'Inductor_SMD', 'L'],
        ['led', 'Device:LED', 'LED_SMD', 'LED'],
    ]
    for family, symbol, library, prefix in families:
        if kind == family:
            for imperial, metric in sizes:
                if size == imperial:
                    selections['symbol'] = symbol
                    selections['machine_solder'] = f'{library}:{prefix}_{imperial}_{metric}Metric'
    if kind == 'resistor' and size == 'quarter_watt_through_hole':
        selections['symbol'] = 'Device:R_Small'
        selections['machine_solder'] = 'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'
        selections['hand_solder'] = selections['machine_solder']
    if kind == 'led' and part.get('taxonomy_4') != 'rgb':
        for diameter in [3, 5, 10]:
            if size == f'{diameter}_mm':
                selections['symbol'] = 'Device:LED'
                selections['machine_solder'] = f'LED_THT:LED_D{diameter}.0mm'
                selections['hand_solder'] = selections['machine_solder']
    if (kind == 'connector' and size == 'header' and part.get('taxonomy_4') == '2_54_mm_pitch'
            and part.get('taxonomy_5') not in ('crimp', 'housing')):
        count_text = str(part.get('taxonomy_6', '')).replace('_pin', '')
        if count_text.isdigit():
            count = int(count_text)
            socket = part.get('taxonomy_7') == 'socket'
            package = 'PinSocket' if socket else 'PinHeader'
            selections['symbol'] = f'Connector_Generic:Conn_01x{count:02d}'
            selections['machine_solder'] = f'Connector_{package}_2.54mm:{package}_1x{count:02d}_P2.54mm_Vertical'
            selections['hand_solder'] = selections['machine_solder']
    if kind == 'mounting_hole' and part.get('hole_style') == 'round':
        # Generic plated holes with a single connected copper pad, no vias.
        plated = {3.0: '3mm_Pad', 3.2: '3.2mm_M3_Pad'}
        entry = plated.get(part.get('hole_diameter_mm'))
        if entry and part.get('hole_plating') == 'plated':
            selections['symbol'] = 'Mechanical:MountingHole_Pad'
            selections['machine_solder'] = f'MountingHole:MountingHole_{entry}'
            selections['hand_solder'] = selections['machine_solder']
        # Only sizes with an exact official nominal diameter are selected.
        sizes = [[2, '2mm'], [2.5, '2.5mm'], [3, '3mm'], [3.2, '3.2mm_M3'], [4, '4mm'], [5, '5mm'], [6, '6mm']]
        for diameter, entry in sizes:
            if part.get('hole_diameter_mm') == diameter and part.get('hole_plating') == 'unplated':
                selections['symbol'] = 'Mechanical:MountingHole'
                selections['machine_solder'] = f'MountingHole:MountingHole_{entry}'
                selections['hand_solder'] = selections['machine_solder']
    # Populate-only package loading for the currently unmatched component
    # batch. These are official KiCad package masters selected by package
    # family; exact pin-aware symbols and manufacturer variants are deferred to
    # the populate-extra/ledger pass.
    package_footprints = {
        'sot_23': 'Package_TO_SOT_SMD:SOT-23',
        'sot_23_3': 'Package_TO_SOT_SMD:SOT-23',
        'sot_23_5': 'Package_TO_SOT_SMD:SOT-23-5',
        'sot_23_8': 'Package_SO:VSSOP-8_2.3x2mm_P0.5mm',
        'sot_143': 'Package_TO_SOT_SMD:SOT-143',
        'sot_223_3': 'Package_TO_SOT_SMD:SOT-223-3_TabPin2',
        'soic_8': 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm',
        'soic_14': 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm',
        'so_16': 'Package_SO:SO-16_3.9x9.9mm_P1.27mm',
        'msop_8': 'Package_SO:MSOP-8_3x3mm_P0.65mm',
        'msop_10': 'Package_SO:MSOP-10_3x3mm_P0.5mm',
        'tssop_16': 'Package_SO:TSSOP-16_4.4x5mm_P0.65mm',
        'qfn_14': 'Package_DFN_QFN:QFN-14-1EP_3x3mm_P0.5mm_EP1.65x1.65mm',
        'qfn_24': 'Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.7x2.7mm',
        'qfn_28': 'Package_DFN_QFN:QFN-28-1EP_5x5mm_P0.5mm_EP3.35x3.35mm',
        'uson_8': 'Package_DFN_QFN:USON-8-1EP_2x2mm_P0.5mm_EP0.8x1.6mm',
        'dfn_8': 'Package_DFN_QFN:DFN-8-1EP_2x2mm_P0.5mm_EP0.8x1.6mm',
        'lqfp_48': 'Package_QFP:LQFP-48_7x7mm_P0.5mm',
        'sod_323': 'Diode_SMD:D_SOD-323',
    }
    if kind == 'ic' and size in package_footprints:
        selections['machine_solder'] = package_footprints[size]
        selections['hand_solder'] = package_footprints[size]
    if kind == 'diode':
        diode_package = part.get('taxonomy_4', '')
        if diode_package in package_footprints:
            selections['machine_solder'] = package_footprints[diode_package]
            selections['hand_solder'] = package_footprints[diode_package]

    if (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('nexperia', 'pesd3v3l4ug'):
        # PESDxL4UF/G/W Rev. 04, UG row of table 3 and figure 11.
        explicit = part.get('kicad') or {}
        if (explicit.get('symbol') == 'Power_Protection:PESD3V3L4UG'
                and explicit.get('machine_solder') == 'Package_TO_SOT_SMD:SOT-353_SC-70-5'):
            part.pop('kicad_review_blocked', None)
        else:
            part['kicad_review_blocked'] = 'PESD3V3L4UG requires the verified common-anode symbol and SOT353 pad order.'
    elif (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('nexperia', '74hc4066bq'):
        if part.get('kicad_symbol_variant') == 'nexperia_74hc4066bq_optional_exposed_land':
            part.pop('kicad_review_blocked', None)
        else:
            part['kicad_review_blocked'] = 'SOT762-1 is 2.5 x 3 mm with an exposed pad; verify all channel pins and pad connection against the manufacturer outline and datasheet.'
    elif (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('toshiba', 'df5a5_6lfu'):
        part.pop('kicad_review_blocked', None)
    # Existing explicit family/populate-extra choices take precedence.
    selections.update(part.get('kicad', {}))
    part['kicad'] = selections
    shunt_parts = {
        ('stmicroelectronics', 'tl431acdt'), ('stmicroelectronics', 'tl431idt'),
        ('texas_instruments', 'tl431aidr'), ('texas_instruments', 'tl431cdr'),
        ('texas_instruments', 'tlv431aidr'),
    }
    if kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('infineon', 'ir2156strpbf'):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved' and partial.get('symbol') == '74xx:74HC595'
                and partial.get('machine_solder') == partial.get('hand_solder')
                    == 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm'):
            part['kicad_symbol_variant'] = 'infineon_ir2156_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.infineon.com/assets/row/public/documents/24/49/ir2156.pdf',
                'Description': 'Infineon IR2156 ballast controller and half-bridge driver, SOIC-14',
            }
    if kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in shunt_parts:
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Reference_Voltage:TL431D'
                and partial.get('machine_solder') == partial.get('hand_solder')
                    == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
            part['kicad_symbol_variant'] = 'tl431_so8_explicit_anodes'
            is_st = part.get('taxonomy_14') == 'stmicroelectronics'
            is_tlv = part.get('taxonomy_15') == 'tlv431aidr'
            part['kicad_symbol_metadata'] = {
                'Datasheet': ('https://www.st.com/resource/en/datasheet/tl431.pdf' if is_st else
                              'https://www.ti.com/lit/ds/symlink/tlv431.pdf' if is_tlv else
                              'https://www.ti.com/lit/ds/symlink/tl431.pdf'),
                'Description': ('TLV431A' if is_tlv else 'TL431') + ' SO-8 shunt regulator; four anode pads',
            }
    infineon_partial_drivers = {
        'ir2101strpbf': ('Driver_FET:IR2101', 'https://www.infineon.com/dgdl/ir2101.pdf?fileId=5546d462533600a4015355c7a755166c'),
        'ir2104strpbf': ('Driver_FET:IR2104', 'https://www.infineon.com/dgdl/ir2104.pdf?fileId=5546d462533600a4015355c7c1c31671'),
        'ir2108strpbf': ('Driver_FET:IR2108', 'https://www.infineon.com/dgdl/ir2108.pdf?fileId=5546d462533600a4015355c7dc321676'),
        'ir2109strpbf': ('Driver_FET:IR2109', 'https://www.infineon.com/dgdl/ir2109.pdf?fileId=5546d462533600a4015355c7e85b1679'),
        'ir2111spbf': ('Driver_FET:IR2111', 'https://www.infineon.com/dgdl/ir2111.pdf?fileId=5546d462533600a4015355c810e51682'),
        'ir2184strpbf': ('Driver_FET:IR2184', 'https://www.infineon.com/dgdl/ir2184.pdf?fileId=5546d462533600a4015355c955e616d4'),
        'ir2103strpbf': ('Driver_FET:IR2103', 'https://www.infineon.com/dgdl/ir2103.pdf?fileId=5546d462533600a4015355c7b54b166f'),
        'irs2103strpbf': ('Driver_FET:IRS2103', 'https://www.infineon.com/dgdl/irs2103.pdf?fileId=5546d462533600a4015356762b71279f'),
    }
    driver = infineon_partial_drivers.get(part.get('taxonomy_15')) if part.get('taxonomy_14') == 'infineon' else None
    if kind == 'ic' and driver:
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved' and partial.get('symbol') == driver[0]
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'infineon_ir2103_family_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': driver[1],
                'Description': 'Infineon high- and low-side gate driver, SOIC-8',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'sensor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('quectel', 'l86_m33')
            and not part.get('kicad_gnss_review_verified')):
        part['kicad_review_blocked'] = 'L86-M33 requires verified GNSS masters and antenna placement requirements.'
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'sensor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in
            {('u_blox', 'neo_f10n'), ('u_blox', 'dan_f10n'), ('u_blox', 'sam_m8q')} and not part.get('kicad_gnss_review_verified')):
        part['kicad_review_blocked'] = 'u-blox GNSS module requires verified masters and module placement requirements.'
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if ((part.get('taxonomy_14'), part.get('taxonomy_15')) == ('u_blox', 'sam_m8q')
                and partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'RF_GPS:SAM-M8Q'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part.pop('kicad_review_blocked', None)
            part['kicad_symbol_variant'] = 'ublox_sam_m8q_partial'
    if ((kind, part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('photointerrupter', 'everlight', 'itr8105'),
            ('photointerrupter', 'everlight', 'itr8402_a'),
            ('sensor', 'liteon', 'ltr_507als_01')}
            and not part.get('kicad_optical_review_verified')):
        part['kicad_review_blocked'] = 'Optical component requires manufacturer pinout, package and verified masters.'
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'sensor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('bosch', 'bmv080') and not part.get('kicad_particulate_review_verified')):
        part['kicad_review_blocked'] = (
            'BMV080 requires a verified symbol and a compatible FPC connector footprint '
            'with sensor-to-connector pin mapping and assembly clearances.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'sensor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('ams', 'ccs811b_jopr')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Sensor_Gas:CCS811'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'ams_ccs811_partial'
        elif not part.get('kicad_ccs811_review_verified'):
            part['kicad_review_blocked'] = (
                'CCS811B-JOPR needs a verified LGA land pattern, exposed-pad paste '
                'and assembly clearances; the legacy 20-pin taxonomy is incorrect.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'sensor' and (part.get('taxonomy_3'), part.get('taxonomy_4'),
                              part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('mq', '6_pin', '', ''), ('pir', '3_pin', '', 'am312')}
            and not part.get('kicad_generic_sensor_review_verified')):
        part['kicad_review_blocked'] = (
            'Sensor requires exact manufacturer and physical module identity, '
            'verified numbered pinout and mechanical drawing.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'switch' and part.get('taxonomy_15') == 'gt_tc026x_hxxx_lx'
            and not part.get('kicad_gt_tc026_review_verified')):
        part['kicad_review_blocked'] = ('GT-TC026X is surface-mount despite the legacy through-hole ID; '
                                        'identify the exact force and height suffix, then verify compatible '
                                        'lands, physical terminal numbering and paired contacts.')
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'switch' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('alps_alpine', 'skr_k') and not part.get('kicad_skrk_review_verified')):
        part['kicad_review_blocked'] = ('SKR_K requires the physical switch manufacturer and full ordering code, '
                                        'then verified contact mapping and footprint.')
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'switch' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('ck', 'pts636') and not part.get('kicad_pts636_review_verified')):
        part['kicad_review_blocked'] = ('C&K PTS636 requires the full ordering code to verify lead style, '
                                        'ground terminals, height and official masters.')
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'antenna' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('yageo', 'ant3216ll00r2400a') and not part.get('kicad_ant3216_review_verified')):
        part['kicad_review_blocked'] = (
            'Yageo ANT3216LL00R2400A requires a verified antenna footprint, '
            'feed and solder terminal mapping, RF layout and official masters.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('infineon', 'slb9665') and not part.get('kicad_slb9665_review_verified')):
        part['kicad_review_blocked'] = (
            'SLB9665 VQ/XQ requires verified official symbol and PG-VQFN-32-13 '
            'footprint: Infineon recommends a 3.6 mm exposed land; the installed '
            'SLB9665xT symbol is for the 28-pin TSSOP variant.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('analog_devices', 'ade7953acpz')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Sensor:ADE7953xCP'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'adi_ade7953_partial'
        elif not part.get('kicad_ade7953_review_verified'):
            part['kicad_review_blocked'] = (
                'ADE7953ACPZ needs verified CP-28-10 land pattern, exposed-pad '
                'connection and assembly clearance.'
            )
            part['kicad']['allow_project_fallback'] = False
            for field in ('symbol', 'machine_solder', 'hand_solder'):
                part['kicad'][field] = ''
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('texas_instruments', 'cc1020rssr') and not part.get('kicad_cc1020_review_verified')):
        part['kicad_review_blocked'] = (
            'CC1020RSSR requires a verified symbol and RSS package and exposed-pad land pattern.'
        )
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == '74xx:74HC595'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'ti_cc1020_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.ti.com/lit/ds/symlink/cc1020.pdf',
                'Description': 'TI CC1020RSSR sub-GHz RF transceiver, 32-pin RSS QFN',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('avia_semiconductor', 'hx711') and not part.get('kicad_hx711_review_verified')):
        part['kicad_review_blocked'] = (
            'HX711 needs a verified SOP-16 footprint and maximum body clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('espressif', 'esp8285h16') and not part.get('kicad_esp8285_review_verified')):
        part['kicad_review_blocked'] = (
            'ESP8285H16 requires verified order identity, symbol and exposed-pad QFN footprint.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'inductor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('taiyo_yuden', 'lbmf1608t100k') and not part.get('kicad_lbmf1608_review_verified')):
        part['kicad_review_blocked'] = (
            'LBMF1608T100K requires a verified land pattern and maximum body clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('infineon_cypress_semicon', 'cy2308sxi_1'),
            ('microchip', 'atf16v8b_15pu'),
    } and not part.get('kicad_clock_pld_review_verified')):
        part['kicad_review_blocked'] = (
            'Clock or PLD device requires a verified symbol and physical package clearances.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('microchip', 'atmega328p_mu') and not part.get('kicad_atmega328p_mu_review_verified')):
        part['kicad_review_blocked'] = (
            'ATmega328P-MU requires verified exposed-pad grounding and package clearances.'
        )
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'MCU_Microchip_ATmega:ATmega328P-M'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'microchip_atmega328p_mu_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://ww1.microchip.com/downloads/cn/DeviceDoc/cn604759.pdf',
                'Description': 'Microchip ATmega328P-MU 32M1-A QFN microcontroller; confirm purchased order code',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('jst', 'sm04b_gh_tf') and not part.get('kicad_sm04b_identity_verified')):
        part['kicad_review_blocked'] = (
            'SM04B-GH-TF needs a confirmed manufacturer identity and exact mechanical drawing.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('wurth_electronics', '61030621121') and not part.get('kicad_61030621121_review_verified')):
        part['kicad_review_blocked'] = (
            'Wurth 61030621121 requires its exact mechanical and PCB drawing; recorded dimensions conflict.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('i_pex', 'u_fl_r_smt_1') and not part.get('kicad_ufl_identity_verified')):
        part['kicad_review_blocked'] = (
            'U.FL connector needs a confirmed manufacturer and complete order code before assigning a footprint.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('rocketscream', 'micro_usb') and not part.get('kicad_rocket_usb_review_verified')):
        part['kicad_review_blocked'] = (
            'Identify the physical micro-USB connector and verify its shield holes, '
            'mating geometry and official masters.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_15') == 'header_female_5x2_1_27_mm_smd'
            and not part.get('kicad_1_27_2x5_socket_review_verified')):
        part['kicad_review_blocked'] = (
            'Unspecified 1.27 mm 2x5 socket requires its manufacturer, order code, '
            'numbering and land pattern before master selection.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'transistor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('vishay_intertech', 'irfl9014trpbf') and not part.get('kicad_irfl9014_review_verified')):
        part['kicad_review_blocked'] = (
            'IRFL9014TRPbF requires a verified footprint with body clearance and drain-tab mapping.'
        )
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Transistor_FET:IRF9540N'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.vishay.com/docs/91195/irfl9014.pdf',
                'Description': 'Vishay IRFL9014 P-channel MOSFET, SOT-223',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'display' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('szhtc', 'qt200h1201') and not part.get('kicad_qt200h1201_review_verified')):
        part['kicad_review_blocked'] = (
            'QT200H1201 requires backlight polarity clarification and a verified FPC connection.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('toshiba', 'uln2003afwg'), ('texas_instruments', 'sn75451bp'),
            ('infineon', 'ir2520dpbf'), ('infineon', 'ir2136strpbf')}
            and not part.get('kicad_driver_review_verified')):
        part['kicad_review_blocked'] = 'Driver requires verified symbol and package assembly clearance.'
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('texas_instruments', 'sn75451bp')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved' and partial.get('symbol') == '74xx:74LS09'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'ti_sn75451b'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.ti.com/lit/ds/symlink/sn75451b.pdf',
                'Description': 'TI SN75451B dual AND peripheral driver, open collector, PDIP-8',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('infineon', 'ir2520dpbf')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Driver_FET:IR2153'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'infineon_ir2520d_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.infineon.com/assets/row/public/documents/24/49/ir2520d.pdf',
                'Description': 'Infineon IR2520D adaptive ballast controller and half-bridge driver, PDIP-8',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('nxp_semiconductors', 'sja1000t_n1_118'), ('texas_instruments', 'sn75176bp')}
            and not part.get('kicad_interface_review_verified')):
        part['kicad_review_blocked'] = 'Interface device requires verified symbol and package assembly clearance.'
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('maxlinear', 'sp232een_l_tr'), ('maxlinear', 'sp3232eben_l_tr'),
            ('maxlinear', 'sp3223eea_l_tr'), ('maxlinear', 'sp3243eea_l_tr')}
            and not part.get('kicad_rs232_review_verified')):
        part['kicad_review_blocked'] = 'RS-232 device requires exact identity, verified symbol and package assembly clearance.'
        part['kicad']['allow_project_fallback'] = False
    # SP232E's pinout has been checked, but its package tolerances have not.
    # Permit only the explicitly registered symbol subset through this guard.
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('maxlinear', 'sp232een_l_tr')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Interface_UART:MAX232'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part.pop('kicad_review_blocked', None)
    # Exact SP3243E pinout is established, but the current orderable package
    # drawing still needs confirmation. Allow only the registered symbol.
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('maxlinear', 'sp3243eea_l_tr')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == '74xx:74HC595'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'exar_sp3243_partial'
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('xlsemi', 'xl1509_5_0e1'), ('diodes', 'ap7361c_3_3v'),
            ('maxlinear', 'sp706sen_l_tr'), ('richtek', 'rt9742cgj5'),
            ('utc_unisonic_tech', '78l05g_ab3_r'), ('texas_instruments', 'uc3854dwtr'),
            ('holtek_semicon', 'ht7533_1'), ('', 'se5218'), ('', 'se5218alg')}
            and not part.get('kicad_power_review_verified')
            and not (part.get('taxonomy_15') in ('se5218', 'se5218alg')
                     and decision_for(part).get('decision') == 'partial_approved'
                     and not decision_for(part).get('symbol')
                     and decision_for(part).get('machine_solder') == 'Package_TO_SOT_SMD:SOT-23-5'
                     and decision_for(part).get('hand_solder') == 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering')
            and not ((part.get('taxonomy_14'), part.get('taxonomy_15')) == ('maxlinear', 'sp706sen_l_tr')
                     and decision_for(part).get('decision') == 'partial_approved'
                     and decision_for(part).get('symbol') == 'Power_Supervisor:DIO705'
                     and not decision_for(part).get('machine_solder')
                     and not decision_for(part).get('hand_solder'))
            and not ((part.get('taxonomy_14'), part.get('taxonomy_15')) == ('holtek_semicon', 'ht7533_1')
                     and decision_for(part).get('decision') == 'partial_approved'
                     and decision_for(part).get('symbol') == 'Regulator_Linear:HT75xx-1-SOT89'
                     and not decision_for(part).get('machine_solder')
                     and not decision_for(part).get('hand_solder'))):
        part['kicad_review_blocked'] = (
            'Power device requires exact identity, verified package geometry, and correct symbol pins.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('utc_unisonic_tech', '78l05g_ab3_r')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Regulator_Linear:L78L05_SOT89'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://datasheet.lcsc.com/datasheet/pdf/24955d8a86386c685cabea257ea319d6.pdf?productCode=C380213',
                'Description': 'UTC 78L05G-AB3-R fixed 5 V 100 mA regulator, SOT-89',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('maxlinear', 'sp706sen_l_tr')
            and decision_for(part).get('decision') == 'partial_approved'
            and decision_for(part).get('symbol') == 'Power_Supervisor:DIO705'
            and not decision_for(part).get('machine_solder') and not decision_for(part).get('hand_solder')):
        part['kicad_symbol_variant'] = 'exar_sp706_partial'
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('analog_devices', 'adm213earsz_reel') and not part.get('kicad_adm213_review_verified')):
        part['kicad_review_blocked'] = (
            'ADM213E requires verified symbol and maximum body and land clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('allegro', 'acs712'), ('silicon_labs', 'si7211_b_00_iv'),
            ('silicon_labs', 'si7201_b_06_iv')}
            and not part.get('kicad_hall_sensor_review_verified')):
        part['kicad_review_blocked'] = (
            'Hall sensor requires verified purchasing identity, package, pinout and assembly clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('vishay_intertech', 'dg419dy_t1_e3'),
            ('onsemi', '74lcx16244mtdx'), ('onsemi', '74vhct244amtcx'),
            ('texas_instruments', 'cd74hc4514m96'),
            ('texas_instruments', 'sn74lvcc4245apwr'),
            ('texas_instruments', 'tpic6b595dwr')}
            and not part.get('kicad_remaining_logic_verified')):
        part['kicad_review_blocked'] = (
            'Logic device requires verified symbol, manufacturer package geometry and body clearance; resolve datasheet contradictions.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('onsemi', '74lcx16244mtdx')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == '74xx:MC74LCX16245DT'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'onsemi_lcx16244_partial'
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and part.get('taxonomy_14') == 'texas_instruments'
            and part.get('taxonomy_15') in {'sn74cbt3244dwr', 'sn74cbtlv3245apwr', 'sn74cb3q3257dbqr'}
            and not part.get('kicad_ti_bus_switch_verified')):
        part['kicad_review_blocked'] = (
            'TI bus switch requires verified symbol function and maximum package body clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and part.get('taxonomy_14') == 'nexperia'
            and part.get('taxonomy_15') in {
                'hef4060bt_653', 'hef4027bt_653', 'hef4014bt', 'hef4021bt_653',
                '74hc4094d_653', 'hef4053bt_653'}
            and not part.get('kicad_nexperia_so16_logic_verified')):
        part['kicad_review_blocked'] = (
            'Nexperia SO16 logic requires verified pin functions and polarity, '
            'compatible lands and maximum body clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'crystal' and part.get('taxonomy_3') == 'smd_5050_8p'
            and part.get('taxonomy_5') == 'saw_resonator'
            and (part.get('taxonomy_14'), part.get('taxonomy_15')) == ('made_in_china', 'ndr_420_315_8p')):
        part['kicad_review_blocked'] = (
            'C2275 needs an exact NDR 420 315 8P drawing confirming signal, case-ground '
            'and unused terminals, contact view and recommended lands.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'idc_box_header'
            and part.get('taxonomy_5') == 'through_hole'
            and (part.get('taxonomy_4'), part.get('taxonomy_6')) in {
                ('2_54_mm_pitch', 'dual_row_10_pin'), ('2_54_mm_pitch', 'dual_row_16_pin'),
                ('2_54_mm_pitch', 'dual_row_20_pin'), ('2_mm_pitch', 'dual_row_10_pin')}
            and not part.get('kicad_idc_header_review_verified')):
        part['kicad_review_blocked'] = (
            'IDC header requires exact order identity, keyed pin numbering, '
            'finished-hole fit, body and mating clearance verification.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'led' and part.get('taxonomy_3') == '1206_bottom'
            and part.get('taxonomy_4') == 'green'
            and not part.get('kicad_1206_led_identity_verified')):
        part['kicad_review_blocked'] = (
            'Legacy bottom-emitting LED identity conflicts with the documented '
            'top-emitting Inolux IN-S126ATG; resolve the intended part before CAD selection.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('texas_instruments', 'cd4067bm96') and not part.get('kicad_cd4067_review_verified')):
        part['kicad_review_blocked'] = (
            'CD4067BM96 requires a verified compatible symbol and DW land pattern '
            'with maximum body clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('texas_instruments', 'sn74abt162244dlrg4'),
            ('texas_instruments', 'sn74lvch16245adlr'),
            ('texas_instruments', 'sn74lvth16245adlr'),
            ('onsemi', '74lcx16374mtdx')}
            and not part.get('kicad_logic_48_review_verified')):
        part['kicad_review_blocked'] = (
            '48-pin logic IC requires verified order-specific package and land geometry, '
            'numbered symbol mapping, electrical types and assembly clearances.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and part.get('taxonomy_14') == 'texas_instruments'
            and part.get('taxonomy_15') in {
                'bq24070rhlr', 'tps5430ddar', 'tps62000dgsr',
                'tps62067dsgr', 'tps60110pwpr'}
            and not part.get('kicad_ti_power_review_verified')):
        part['kicad_review_blocked'] = (
            'TI power IC requires verified pin mapping, compatible land and package '
            'clearance, and exposed-pad electrical and assembly checks where applicable.'
        )
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (part.get('taxonomy_15') == 'tps60110pwpr'
                and partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == '74xx:74HC595'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part.pop('kicad_review_blocked', None)
            part['kicad_symbol_variant'] = 'ti_tps60110_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.ti.com/lit/ds/symlink/tps60110.pdf',
                'Description': 'TI TPS60110 5 V regulated charge pump, PowerPAD connects to PGND',
            }
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('renesas', 'at25df321a_sh_t')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Memory_Flash:AT25SF081-SSHD-X'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'atmel_at25df321a_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.renesas.com/en/document/dst/at25df321a-datasheet',
                'Description': 'AT25DF321A 32-Mbit dual-I/O SPI flash, 8S2 SOIC-8',
            }
    ir21xx = {'ir2110strpbf': 'IR2110S', 'ir2112spbf': 'IR2112S', 'ir2113strpbf': 'IR2113S'}
    if (kind == 'ic' and part.get('taxonomy_14') == 'infineon'
            and part.get('taxonomy_15') in ir21xx):
        master = ir21xx[part['taxonomy_15']]
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Driver_FET:' + master
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            datasheet = ('https://www.infineon.com/assets/row/public/documents/24/49/infineon-ir2112-ds-en.pdf'
                         if master == 'IR2112S' else
                         'https://www.infineon.com/assets/row/public/documents/24/49/infineon-ir2110-datasheet-en.pdf')
            part['kicad_symbol_metadata'] = {
                'Datasheet': datasheet,
                'Description': f'Infineon {master} high and low side gate driver, SOIC-16W',
            }
        elif not part.get('kicad_ir21xx_so16w_review_verified'):
            part['kicad_review_blocked'] = (
                'IR21xx SOIC-16W requires verified numbered pins, lead position and '
                'compatible lands, maximum-body courtyard and high-voltage clearances.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('shanghai_belling', 'bl1117_33cx')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Regulator_Linear:AMS1117-3.3'):
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://datasheet.lcsc.com/lcsc/2304140030_BL-Shanghai-Belling-BL1117-33CX_C5400.pdf',
                'Description': 'Shanghai Belling BL1117-33CX 3.3 V regulator',
            }
        elif partial.get('decision') != 'partial_approved':
            part['kicad_review_blocked'] = (
                'BL1117 requires tab-net confirmation and maximum-body courtyard '
                'before the symbol and footprint are approved together.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('microchip', 'at89c2051_24pu')):
        partial = decision_for(part)
        symbol_only = (partial.get('decision') == 'partial_approved'
                       and partial.get('symbol') == 'MCU_Microchip_8051:AT89C2051-24P'
                       and not partial.get('machine_solder') and not partial.get('hand_solder'))
        if symbol_only:
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://ww1.microchip.com/downloads/en/DeviceDoc/doc0368.pdf',
                'Description': 'Microchip AT89C2051-24PU 8051 microcontroller, PDIP-20',
            }
        elif not part.get('kicad_at89c2051_dip_review_verified'):
            part['kicad_review_blocked'] = (
                'AT89C2051 PDIP requires verified pinout, formed-lead and finished-hole fit, '
                'and a courtyard containing the maximum package body and flash.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and part.get('taxonomy_14') == 'stmicroelectronics'
            and part.get('taxonomy_15') in {'viper12adipe', 'viper22adipe'}):
        partial = decision_for(part)
        symbol_only = (partial.get('decision') == 'partial_approved'
                       and partial.get('symbol') == 'Regulator_Switching:VIPer22ADIP-E'
                       and not partial.get('machine_solder') and not partial.get('hand_solder'))
        if symbol_only:
            product = ('viper12a-e' if part.get('taxonomy_15') == 'viper12adipe'
                       else 'viper22adip-e')
            part['kicad_symbol_metadata'] = {
                'Datasheet': f'https://www.st.com/en/power-management/{product}.html',
                'Description': 'ST VIPer offline switching converter, DIP-8',
            }
        elif not part.get('kicad_viper_dip_review_verified'):
            part['kicad_review_blocked'] = (
                'VIPer DIP requires verified pin functions, finished-hole and formed-lead fit, '
                'and maximum body and high-voltage clearances.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('microchip', 'mcp1700t_3302e_tt'),
            ('richtek', 'rt9080_33'), ('texas_instruments', 'tps613222a'),
            } and not part.get('kicad_sot_regulator_review_verified')):
        part['kicad_review_blocked'] = (
            'SOT regulator requires verified identity, numbered pins, land pattern '
            'and maximum package clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('jiangsu_changjing_electronics_technology_co_ltd', 'cj78l05')):
        part['kicad']['allow_project_fallback'] = False
        part['kicad_review_blocked'] = (
            'CJ78L05 requires verified tab connection and SOT-89 land geometry.'
        )
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Regulator_Linear:L78L05_SOT89'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'jscj_cj78l05_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://pdf.voron.ua/files/pdf/CJ/VoltageRegulators/CJ78L05_SOT89_3L.pdf',
                'Description': 'Jiangsu Changjing CJ78L05 fixed 5 V regulator, SOT-89-3L',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
            ('wch', 'ch343g'), ('wch', 'ch343p'), ('corechips', 'sl21a')
            } and not part.get('kicad_usb_ic_review_verified')):
        part['kicad_review_blocked'] = (
            'USB IC needs verified package and land geometry, numbered pin mapping '
            'and compatible symbol and footprint.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('wch', 'ch343g')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Interface_USB:CH343G'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'wch_ch343g_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.wch-ic.com/downloads/CH343DS1_PDF.html',
                'Description': 'WCH CH343G USB to UART, SOP-16; confirm purchased order code',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('corechips', 'sl21a')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == '74xx:74HC595'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'corechips_sl21a_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://datasheet.lcsc.com/lcsc/1811151645_CoreChips-SL2-1A_C192893.pdf',
                'Description': 'CoreChips SL2.1A USB 2.0 four-port hub controller, SOP-16',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'connector' and part.get('taxonomy_3') == 'terminal_block'
            and part.get('taxonomy_5') == 'right_angle'
            and (part.get('taxonomy_4'), part.get('taxonomy_6')) in {
                ('3_81_mm_pitch', '4_pin'), ('5_08_mm_pitch', '2_pin')}
            and not part.get('kicad_kangnex_right_angle_review_verified')):
        part['kicad_review_blocked'] = (
            'Kangnex plug-in header needs verified contact and mating orientation, '
            'finished holes, body clearance and a compatible footprint.'
        )
    if (kind == 'switch' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('alps_alpine', 'skrpace010')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Switch:SW_Push'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'alps_skrpace010_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://tech.alpsalpine.com/cms.media/product_catalog_ta_02_skrp_en_2cd80f610b.pdf',
                'Description': 'Alps Alpine SKRPACE010 four-terminal normally open tactile switch',
            }
        elif not part.get('kicad_skrpace010_review_verified'):
            part['kicad_review_blocked'] = (
                'SKRPACE010 needs formal assembly tolerances, '
                'and verified duplicate-pad contact mapping.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'switch' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('switronic', 'it_1109s')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Switch:SW_Push'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'switronic_it1109s_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://cdn.promelec.ru/upload/items/2022/08/10/IT-1102W--IT1109_.pdf',
                'Description': 'Switronic IT-1109S four-terminal normally open tactile switch',
            }
        elif not part.get('kicad_it_1109s_review_verified'):
            part['kicad_review_blocked'] = (
                'IT-1109S needs a verified official footprint, contact mapping, '
                'body tolerances and hand-solder applicability.'
            )
            part['kicad']['allow_project_fallback'] = False
    if (kind == 'display' and part.get('taxonomy_3') == 'lcd'
            and part.get('taxonomy_4') == 'character'
            and part.get('taxonomy_5') == '16_by_2'
            and part.get('taxonomy_6') == 'backlight_yellow'
            and not part.get('kicad_yellow_lcd_review_verified')):
        part['kicad_review_blocked'] = (
            'Yellow 16x2 LCD needs an exact module identity, numbered pins, '
            'backlight wiring, mechanical drawing and PCB connection layout.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('intel_altera', 'epm1270t144c5n')
            and not part.get('kicad_epm1270t144_review_verified')):
        part['kicad_review_blocked'] = (
            'EPM1270T144 needs its exact numbered pin and bank map, package '
            'drawing, land fit, assembly and maximum-clearance verification.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'header'
            and part.get('taxonomy_4') == '1_27_mm_pitch'
            and part.get('taxonomy_5') == 'through_hole'
            and part.get('taxonomy_6') == '50_pin'
            and not part.get('taxonomy_7') and not part.get('taxonomy_14') and not part.get('taxonomy_15')):
        part['kicad_review_blocked'] = (
            'C3408 needs verified square-tail tolerances, finished hole fit and a '
            'numbered 1x50 1.27 mm pattern. Nominal drawing dimensions are for display only.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'header'
            and part.get('taxonomy_4') in {'2_54_mm_pitch', '2_mm_pitch'}
            and part.get('taxonomy_5') == 'through_hole'
            and part.get('taxonomy_6') == 'right_angle_dual_row_80_pin'
            and not part.get('kicad_boomele_80_header_review_verified')):
        part['kicad_review_blocked'] = (
            'BOOMELE 2x40 right-angle header needs exact order drawing, numbering, '
            'finished-hole fit and body and mating clearance verification.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'header'
            and part.get('taxonomy_4') == '2_mm_pitch'
            and part.get('taxonomy_5') == 'through_hole'
            and part.get('taxonomy_6') == 'right_angle_40_pin'
            and not part.get('kicad_boomele_2mm_reverse_header_review_verified')):
        part['kicad_review_blocked'] = (
            'BOOMELE 2 mm reverse-bent header requires its exact drawing, leg '
            'orientation, pin numbering, finished-hole fit and mating clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('boomele_boom_precision_elec', 'dc003_with_head_1_0')
            and not part.get('kicad_boomele_dc003_review_verified')):
        part['kicad_review_blocked'] = (
            'DC003 jack requires confirmed DC-003A variant, numbered contact and '
            'mounting layout, finished holes and mating clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'xh'
            and part.get('taxonomy_4') == '2_5_mm_pitch'
            and part.get('taxonomy_5') == 'through_hole'
            and part.get('taxonomy_6') in {'3_pin', '5_pin', '6_pin'}
            and not part.get('kicad_boomele_xh_review_verified')):
        part['kicad_review_blocked'] = (
            'BOOMELE XH header requires verified contact numbering, '
            'body and mating clearance, and finished-hole fit.'
        )
    if (kind == 'connector' and part.get('taxonomy_3') == 'jst_ph'
            and part.get('taxonomy_14') == 'boomele_boom_precision_elec'
            and part.get('taxonomy_15') in {'ph_2a', 'ph_3a', 'ph_4a', 'ph_5a', 'ph_6aw'}
            and not part.get('kicad_boomele_ph_review_verified')):
        part['kicad_review_blocked'] = (
            'BOOMELE PH connector requires verified pin-one orientation, '
            'manufacturer-specific dimensions and finished-hole and mating fit.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and part.get('taxonomy_3') == 'usb_a'
            and (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
                ('shenzhen_jing_tuo_jin_electronics', '912121a2023s10100'),
                ('jing_extension_of_the_electronic_co', '902_131a1011d10100'),
                ('jing_extension_of_the_electronic_co', '901_211a1021d10100'),
                ('jing_extension_of_the_electronic_co', '902_131a1021d10100'),
                ('jing_extension_of_the_electronic_co', '903_232a1011d10100'),
                ('jing_extension_of_the_electronic_co', '907_111a1012d10200'),
            } and not part.get('kicad_jing_usb_a_review_verified')):
        part['kicad_review_blocked'] = (
            'Jing USB-A requires its exact numbered contact mapping, '
            'mounting layout, finished-hole or land fit and mating clearance.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('jst', 'bm16b_srss_tb') and not part.get('kicad_jst_bm16b_review_verified')):
        part['kicad_review_blocked'] = (
            'BM16B-SRSS-TB requires a verified 16-contact SH top-entry footprint, '
            'numbering, mounting pads and body and mating clearance.'
        )
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('korean_hroparts_elec', 'typec31m12')
            and not part.get('kicad_hro_typec31m12_review_verified')):
        part['kicad_review_blocked'] = (
            'TYPE-C-31-M-12 requires verified contact lands, rear shell slots, '
            'shield mapping and board-edge mating clearance.'
        )
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Connector:USB_C_Receptacle_USB2.0_16P'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part.pop('kicad_review_blocked', None)
    if (kind == 'connector' and part.get('taxonomy_3') == 'usb_c'
            and part.get('taxonomy_15') == 'usb_c_12_pin_generic'
            and not part.get('kicad_generic_usb_c_review_verified')):
        part['kicad_review_blocked'] = (
            'Generic USB-C connector requires an exact manufacturer and part number, '
            'a drawing, verified pin mapping and compatible PCB geometry.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'connector' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('shou_han', 'type_c_16pin_2md_073')
            and not part.get('kicad_shou_han_073_review_verified')):
        part['kicad_review_blocked'] = (
            'SHOU HAN TYPE-C 16PIN 2MD(073) requires verified contact mapping, '
            'shell slots, locating pegs and PCB edge.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'transistor' and
            (part.get('taxonomy_14'), part.get('taxonomy_15')) in {
                ('infineon_technologies', 'irf7413trpbf'),
                ('infineon_technologies', 'irf7832trpbf'),
                ('infineon_technologies', 'irf7404trpbf'),
                ('infineon_technologies', 'irf7416trpbf'),
                ('apec_advanced_power_elec', 'ap4435gm'),
                ('apec_advanced_power_elec', 'ap4953gm'),
                ('onsemi', 'fds4935bz'),
            } and not part.get('kicad_so8_mosfet_review_verified')):
        part['kicad_review_blocked'] = (
            'SO-8 MOSFET requires verified numbered transistor functions, '
            'package drawing, compatible lands and body clearance.'
        )
    if (kind == 'transistor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('apec_advanced_power_elec', 'ap4435gm')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Transistor_FET:FDS9435A'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://xonstorage.blob.core.windows.net/pdf/apec_ap4435gm_apr22_xonlink.pdf',
                'Description': 'APEC AP4435GM P-channel MOSFET, SO-8',
            }
            part.pop('kicad_review_blocked', None)
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('diodes', 'ap2112k_3_3')
            and not part.get('kicad_ap2112_review_verified')):
        part['kicad_review_blocked'] = (
            'AP2112K-3.3 requires an exact orderable suffix and verified '
            'compatible lands and package clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('texas_instruments', 'tl494cn')
            and not part.get('kicad_tl494cn_review_verified')):
        part['kicad_review_blocked'] = (
            'TL494CN requires verified PDIP body and lead-hole '
            'clearances and verified symbol electrical types.'
        )
    if (kind == 'ic' and part.get('taxonomy_14') == 'texas_instruments'
            and part.get('taxonomy_15') == 'tl431aclp'
            and not part.get('kicad_tl431aclp_review_verified')):
        part['kicad_review_blocked'] = (
            'TI TL431ACLP requires its manufacturer-specific LP pin order and '
            'a verified straight-lead footprint and finished-hole fit.'
        )
    if (kind == 'ic' and part.get('taxonomy_14') == 'texas_instruments'
            and part.get('taxonomy_15') == 'tl594cdr'
            and not part.get('kicad_tl594cdr_review_verified')):
        part['kicad_review_blocked'] = (
            'TL594CDR requires a verified symbol and SOIC body and protrusion '
            'clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('diodes', 'ap2127k_3_3trg1')
            and not part.get('kicad_ap2127_review_verified')):
        part['kicad_review_blocked'] = (
            'AP2127K fixed regulator requires verified pin 4 no-connect, '
            'compatible lands and package clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('texas_instruments', 'pca9554pw')
            and not part.get('kicad_pca9554pw_review_verified')):
        part['kicad_review_blocked'] = (
            'PCA9554PW requires an exact orderable part, verified symbol, '
            'compatible lands and package protrusion clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('texas_instruments', 'cd4016bm96')
            and not part.get('kicad_cd4016bm96_review_verified')):
        part['kicad_review_blocked'] = (
            'CD4016BM96 requires verified SOIC body and protrusion clearance '
            'and compatible lands before footprint selection.'
        )
    if (kind == 'ic' and part.get('taxonomy_14') == 'wch'
            and part.get('taxonomy_15') in ('ch340e', 'ch342f')
            and not part.get('kicad_wch_usb_review_verified')):
        part['kicad_review_blocked'] = (
            'WCH USB converter requires verified pinout, exact package drawing, '
            'lands and compatible symbol and footprint.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('texas_instruments', 'ads1219ipw') and not part.get('kicad_ads1219_review_verified')):
        part['kicad_review_blocked'] = (
            'ADS1219IPW requires a verified TSSOP-specific symbol, '
            'compatible lands and package protrusion clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('infineon', 'cy8cmbr3102') and not part.get('kicad_cy8cmbr3102_review_verified')):
        part['kicad_review_blocked'] = (
            'CY8CMBR3102 needs the exact SOIC order code, multifunction symbol '
            'review and verified package clearance.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('my_semi', 'my1690x_16s') and not part.get('kicad_my1690x_review_verified')):
        part['kicad_review_blocked'] = (
            'MY1690X-16S requires confirmed manufacturer identity, a verified '
            'pin-compatible symbol and package clearance and land-pattern review.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('espressif', 'esp_12s') and not part.get('kicad_esp12s_review_verified')):
        part['kicad_review_blocked'] = (
            'ESP-12S exact module identity, dimensional conflict, numbered '
            'contacts, compatible masters and antenna clearance require review.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15'))
            == ('winbond', 'w25q16jvuxiq')):
        if selections.get('symbol') in ('', 'Memory_Flash:W25Q32JVZP'):
            selections['symbol'] = 'Memory_Flash:W25Q16JVSS'
        if not part.get('kicad_winbond_ux_review_verified'):
            part['kicad_review_blocked'] = (
                'W25Q16JV UX requires a verified eight-terminal footprint without '
                'an exposed pad and a reviewed land pattern.'
            )
    if (kind == 'ic' and part.get('taxonomy_14') == 'microchip'
            and part.get('taxonomy_15') in {'attiny404_ssnr', 'attiny1604_ssnr'}
            and not part.get('kicad_attiny_soic14_review_verified')
            and 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm' in
            (selections.get('machine_solder'), selections.get('hand_solder'))):
        part['kicad_review_blocked'] = (
            'ATtiny SOIC-14 body protrusion clearance '
            'and the manufacturer land pattern need review.'
        )
    if (kind == 'ic' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('infineon', 'slb9670') and not part.get('kicad_slb9670_review_verified')):
        part['kicad_review_blocked'] = (
            'SLB9670 requires verified official symbol and PG-VQFN-32-13 '
            'footprint: Infineon recommends a 3.6 mm exposed land.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'transformer' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('coilcraft', 'rfcmf1220100m4t') and not part.get('kicad_rfcmf_review_verified')):
        part['kicad_review_blocked'] = (
            'Walsin RFCMF1220100M4T requires verified PCB lands and terminal mapping; '
            'the legacy Coilcraft identity and 12 x 10 mm geometry were incorrect.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'battery' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('maxell', 'ml414h') and not part.get('kicad_ml414h_review_verified')):
        part['kicad_review_blocked'] = (
            'Resolve the 6.8 mm Maxell identity against the 4.8 mm Seiko ML414H '
            'project candidate, terminal variant and PCB land pattern.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'buzzer' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('mu_rata', 'mlt_8530') and not part.get('kicad_mlt8530_review_verified')):
        part['kicad_review_blocked'] = (
            'Huaneng MLT-8530 requires manufacturer land pattern, polarity, '
            'dummy pads and verified official masters.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'buzzer' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('hydz', 'hyg9605b') and not part.get('kicad_hyg9605b_review_verified')):
        part['kicad_review_blocked'] = (
            'HYG-9605B needs a verified PCB land pattern, polarity mapping and '
            'compatible official masters before CAD release.'
        )
        part['kicad']['allow_project_fallback'] = False
    if (kind == 'buzzer' and part.get('taxonomy_14') == 'jiangsu_huaneng_elec'
            and part.get('taxonomy_15') in {'hnd_2310b', 'hnd_2319', 'hnd_3015b'}
            and not part.get('kicad_buzzer_review_verified')):
        part['kicad_review_blocked'] = (
            'Huaneng buzzer needs verified exact mechanical drawing, polarity, '
            'finished-hole fit and compatible masters before CAD release.'
        )
    # The linked 47 uF B-case part is not the 4.7 uF A-case capacitor in the
    # catalogue identity. Preserve the conflict until procurement is resolved.
    if (kind == 'capacitor' and part.get('taxonomy_3') == '3216_avx_a'
            and part.get('taxonomy_4') == 'tantalum'
            and part.get('taxonomy_5') == '4_7_micro_farad'
            and part.get('taxonomy_6') == '16_volt'
            and part.get('part_number_manufacturer') == 'CA45-B016K476T'):
        part['kicad_review_blocked'] = (
            'Linked 47 uF 3528 B-case part conflicts with the 4.7 uF 3216 A-case '
            'identity; resolve procurement and verify the selected part before CAD.'
        )
    # A can diameter and height do not establish lead spacing or SMD lands.
    electrolytic_identity = {
        ('6_3_mm_diameter_7_7_mm_tall', '220_micro_farad', '10_volt'),
        ('8_mm_diameter_14_5_mm_tall', '680_micro_farad', '16_volt'),
        ('8_mm_diameter_6_5_mm_tall', '220_micro_farad', '10_volt'),
    }
    if (kind == 'capacitor' and part.get('taxonomy_4') == 'electrolytic'
            and (part.get('taxonomy_3'), part.get('taxonomy_5'), part.get('taxonomy_6')) in electrolytic_identity
            and not (part.get('manufacturer') and part.get('part_number_manufacturer'))):
        part['kicad_review_blocked'] = (
            'Exact electrolytic manufacturer and part number are missing; verify '
            'mounting, polarity, lead or land geometry and tolerances before CAD.'
        )
    # Keep independent land, locating pin and finished-hole issues.
    clearance_candidates = {
        ('jiangsu_changjing_electronics_technology_co_ltd', 'cj431_ta'): {
            'Package_TO_SOT_THT:TO-92_Inline'},
        ('analog_devices', 'adxl345'): {'Package_LGA:LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y'},
        ('bosch', 'bmp388'): {
            'Package_LGA:ST_HLGA-10_2x2mm_P0.5mm_LayoutBorder3x2y',
            'Package_LGA:Rohm_MLGA010V020A_LGA-10_2x2mm_P0.45mm_LayoutBorder2x3y'},
        ('vishay', 'tcrt5000l'): {'OptoDevice:Vishay_TCRT5000'},
        ('everlight', 'pt204_6b'): {'LED_THT:LED_D3.0mm'},
        ('everlight', 'pt333_3b'): {'LED_THT:LED_D5.0mm'},
    }
    candidates = clearance_candidates.get((part.get('taxonomy_14'), part.get('taxonomy_15')), set())
    if (kind == 'sensor' and (part.get('taxonomy_14'), part.get('taxonomy_15')) ==
            ('vishay', 'tcrt5000l')):
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'Sensor_Proximity:CNY70'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'vishay_tcrt5000l_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.vishay.com/docs/83760/tcrt5000.pdf',
                'Description': 'Vishay TCRT5000L reflective sensor, long leads',
            }
    if (any(selections.get(field) in candidates for field in ('machine_solder', 'hand_solder'))
            and not part.get('kicad_everlight_photo_verified')):
        part['kicad_review_blocked'] = (
            'Manufacturer land pattern or finished-hole clearance '
            'requires verification for the selected footprint; verify a compatible master.'
        )
    # The exact reverse-mount LED master has 1.35 mm lands; OPSCO's drawing
    # recommends 1.8 mm. Verify that difference and the board cutout first.
    if (part.get('taxonomy_2') == 'led' and part.get('taxonomy_6') == 'opsco_optoelectronics'
            and part.get('taxonomy_7') == 'sk6812mini_e'
            and not part.get('kicad_opsco_reverse_review_verified')
            and any(selections.get(field) == 'LED_SMD:LED_SK6812MINI-E_3.2x2.8mm_P1.5mm_ReverseMount'
                    for field in ('machine_solder', 'hand_solder'))):
        part['kicad_review_blocked'] = (
            'SK6812MINI-E land dimensions differ from the manufacturer recommendation; '
            'verify land compatibility and reverse-mount cutout clearance.'
        )
    # Xinglight's distributor-linked 1010 drawing assigns 1 DOUT and 2 VDD,
    # opposite the WS2812B symbol; the 1.5 mm EC15 footprint also differs.
    if (part.get('taxonomy_2') == 'led' and part.get('taxonomy_6') == 'xinglight'
            and part.get('taxonomy_7') == '1010rgbc'
            and (selections.get('symbol') == 'LED:WS2812B' or
                 any(selections.get(field) == 'LED_SMD:LED_SK6812_EC15_1.5x1.5mm'
                     for field in ('machine_solder', 'hand_solder')))):
        part['kicad_review_blocked'] = (
            'Xinglight 1010 drawing differs from the WS2812B symbol pinout and '
            'the EC15 land geometry; verify exact suffix, pinout and lands.'
        )
    # OPSCO SIDE-A has unequal recommended lands and gaps; the superficially
    # similar Xinglight 4020 uses four identical lands at 0.85 mm pitch.
    if (part.get('taxonomy_2') == 'led' and part.get('taxonomy_6') == 'opsco_optoelectronics'
            and part.get('taxonomy_7') == 'sk6812side_a'
            and any(selections.get(field) == 'LED_SMD:LED_Xinglight_XL-4020RGBC-2812B_4x2mm_P0.85mm'
                    for field in ('machine_solder', 'hand_solder'))):
        part['kicad_review_blocked'] = (
            'SK6812SIDE-A recommended lands differ from the Xinglight 4020 footprint; '
            'verify pad geometry and maximum body clearance.'
        )
    if (part.get('taxonomy_2') == 'led' and part.get('taxonomy_6') == 'opsco_optoelectronics'
            and part.get('taxonomy_7') == 'sk6812side_a'):
        part['kicad']['allow_project_fallback'] = False
        partial = decision_for(part)
        if (partial.get('decision') == 'partial_approved'
                and partial.get('symbol') == 'LED:SK6812'
                and not partial.get('machine_solder') and not partial.get('hand_solder')):
            part['kicad_symbol_variant'] = 'opsco_sk6812side_a_partial'
            part['kicad_symbol_metadata'] = {
                'Datasheet': 'https://www.lcsc.com/product-detail/C5378721.html',
                'Description': 'OPSCO SK6812SIDE-A side-emitting addressable RGB LED; confirm ordered suffix',
            }
            part.pop('kicad_review_blocked', None)
    if ((part.get('taxonomy_14'), part.get('taxonomy_15')) == ('onsemi', 'sg3525ang')
            and selections.get('symbol') == 'Regulator_Controller:SG3525'):
        part['kicad_review_blocked'] = (
            'SG3525 symbol marks the reference output as a power input; '
            'verify a symbol with correct electrical pin types.'
        )
    if ((part.get('taxonomy_14'), part.get('taxonomy_15')) == ('st', 'lsm9ds1tr')
            and selections.get('symbol') == 'Sensor_Motion:LSM9DS1'):
        part['kicad_review_blocked'] = (
            'LSM9DS1 symbol marks pins 5 and 6 as outputs although they '
            'also select I2C addresses; verify their electrical pin types.'
        )

    apply_decision(part)
