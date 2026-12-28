"""Run with tmp/intake_render_env/Scripts/python.exe. Never create images."""
import argparse
import hashlib
from importlib import import_module
import json
import sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from kicad_agents.display_render import generate, RECIPES
from kicad_agents import display_render_te_2041021_4
from kicad_agents import display_render_fh34srj_6s_0_5sh_50
from kicad_agents import display_render_te_4_1734839_0
from kicad_agents import display_render_df40hc_3_0_70ds_0_4v_51
from kicad_agents import display_render_sim5320a
from kicad_agents import display_render_ds2413p_plus
from kicad_agents import display_render_irlb8721pbf
from kicad_agents import display_render_tsmp96000tt
from kicad_agents import display_render_aps6404l_3sqr_sn
from kicad_agents import display_render_gp8403_tc50_ew
from kicad_agents import display_render_lm317mabdtg
from kicad_agents import display_render_mps2907a_range_200_300
from kicad_agents import display_render_nrf52840_qiaa_r
from kicad_agents import display_render_tps63060dscr
from kicad_agents import display_render_s70ks1281dpbhv020
from kicad_agents import display_render_ga1a1s202wp
from kicad_agents import display_render_hdc1008ypar
from kicad_agents import display_render_ds1841n_plus
from kicad_agents import display_render_hmc5883l_t
from kicad_agents import display_render_tmp006aiyzfr
from kicad_agents import display_render_ens161_blgm
from kicad_agents import display_render_bh1750fvi_tr
from kicad_agents import display_render_as7341_dlgm
from kicad_agents import display_render_bmp580
from kicad_agents import display_render_bmp183
from kicad_agents import display_render_hts221tr
from kicad_agents import display_render_lps33wtr
from kicad_agents import display_render_lps35hwtr
from kicad_agents import display_render_fxos8700cqr1
from kicad_agents import display_render_fxas21002c
from kicad_agents import display_render_lis2mdltr
from kicad_agents import display_render_lsm303agrtr
from kicad_agents import display_render_mpu_9150
from kicad_agents import display_render_cp2105_f01_gmr
from kicad_agents import display_render_ina3221airgvr
from kicad_agents import display_render_bq24074rgtr
from kicad_agents import display_render_tssp77038tr
from kicad_agents import display_render_as7262_blgt
from kicad_agents import display_render_tps62133rgtt
from kicad_agents import display_render_attiny10_mahr
from kicad_agents import display_render_ug_9664hddag01
from kicad_agents import display_render_ug_2832hsweg04
from kicad_agents import display_render_mpu_6050
from kicad_agents import display_render_mpu_6000
from kicad_agents import display_render_icm_20649
from kicad_agents import display_render_pic16f1455_i_ml
from kicad_agents import display_render_2450at18b100e
from kicad_agents import display_render_bmp585
from kicad_agents import display_render_ch552p
from kicad_agents import display_render_tps65131rger
from kicad_agents import display_render_spx29302t5_l_tr
from kicad_agents import display_render_r_78e5_0_1_0
from kicad_agents import display_render_a4988settr_t
from kicad_agents import display_render_ss12d07vg5_087
from kicad_agents import display_render_ms580314ba01_50
from kicad_agents import display_render_as7331_aqft
from kicad_agents import display_render_stm32wb5mmgh6tr
from kicad_agents import display_render_lm73100rpwr
from kicad_agents import display_render_tssp57038tt1
from kicad_agents import display_render_tsop57238tt1
from kicad_agents import display_render_ts3usb30rswr
from kicad_agents import display_render_ms860702ba01_50
from kicad_agents import display_render_m24c02_fmc6tg
from kicad_agents import display_render_pt17_21c_l41_tr8
from kicad_agents import display_render_mx25r8035fzuil0
from kicad_agents import display_render_nx1029x_115
from kicad_agents import display_render_mpsa18g
from kicad_agents import display_render_mcp2222_i_reb
from kicad_agents import display_render_tps63031dskr
from kicad_agents import display_render_nrv2012t1r5ngf
from kicad_agents import display_render_drv8411arter
from kicad_agents import display_render_ysmc0420v_4r7m
from kicad_agents import display_render_nc7sz14l6x
from kicad_agents import display_render_mmz2012y152bt000
from kicad_agents import display_render_te_292303_1
from kicad_agents import display_render_mc33926pnbr2
from kicad_agents import display_render_drv8811pwpr
from kicad_agents import display_render_fsm2jmtr
from kicad_agents import display_render_fdma1024nz
from kicad_agents import display_render_mpz2012s221at000
from kicad_agents import display_render_sht41_ad1b_r2
from kicad_agents import display_render_sht30_dis_b2_5ks
from kicad_agents import display_render_si1145_a10_gmr
from kicad_agents import display_render_rfm95w_915s2
from kicad_agents import display_render_l3gd20tr
from kicad_agents import display_render_vl6180xv0nr_1
from kicad_agents import display_render_tsl25911fn
from kicad_agents import display_render_mpm3610gqv_z
from kicad_agents import display_render_ft232hq_reel
from kicad_agents import display_render_esp32_p4nrw32x
from kicad_agents import display_render_veml7700_tt
from kicad_agents import display_render_stmpe811qtr
from kicad_agents import display_render_mlx90393slw_aba_011_re
from kicad_agents import display_render_max3421eehj_plus
from kicad_agents import display_render_cc3000mod
from kicad_agents import display_render_is31fl3741_qfls4_tr
from kicad_agents import display_render_molex_52892_1095
from kicad_agents import display_render_cma_4544pf_w
from kicad_agents import display_render_tps61030rsar
from kicad_agents import display_render_spw2430hr5h_b
from kicad_agents import display_render_2500at44m0400e
from kicad_agents import display_render_stc31_c_r3
from kicad_agents import display_render_sgp40_d_r4
from kicad_agents import display_render_sgp30_2_5k
from kicad_agents import display_render_in100_q1_r_rc1i
from kicad_agents import display_render_fe310_g002
from kicad_agents import display_render_as7343_dlgm
from kicad_agents import display_render_as3935_bqft
from kicad_agents import display_render_tmc6300_la
from kicad_agents import display_render_stts22htr
from kicad_agents import display_render_mpu_9250
from kicad_agents import display_render_vl53l5cxv0gc_1
from kicad_agents import display_render_veml6070
from kicad_agents import display_render_tps63070rnmr
from kicad_agents import display_render_rfd77101
from kicad_agents import display_render_mma8452qr1
from kicad_agents import display_render_mcp25625_e_ml
from kicad_agents import display_render_lps28dfwtr
from kicad_agents import display_render_ts3usb221arser
from kicad_agents import display_render_tlc5940rhbr
from kicad_agents import display_render_stg3856qtr
from kicad_agents import display_render_mcp9600_e_mx
from kicad_agents import display_render_lsm6dsv16xtr
from kicad_agents import display_render_e19_915m30s
from kicad_agents import display_render_rb1_125bag1a
from kicad_agents import display_render_max30101efd_t
from kicad_agents import display_render_mkl02z32vfg4
from kicad_agents import display_render_ekmc4607112k
from kicad_agents import display_render_cy8c5868lti_lp039
from kicad_agents import display_render_mimxrt1062dvj6b
from kicad_agents import display_render_sfh_4641_z
from kicad_agents import display_render_lm7805ct_nopb
from kicad_agents import display_render_tcs34725fn
from kicad_agents import display_render_vlc5045t_6r8m
from kicad_agents import display_render_dfe252012f_3r3m_p2
from kicad_agents import display_render_vlf4012at_2r2m1r5
from kicad_agents import display_render_nr5040t6r8m
from kicad_agents import display_render_tps61090rsar
from kicad_agents import display_render_aonr21307
from kicad_agents import display_render_da16200mod_aac4wa32
from kicad_agents import display_render_bourns_msmf250
from kicad_agents import display_render_ti_tps259573dsgr
from kicad_agents import display_render_st_lsm9ds0tr
from kicad_agents import display_render_abracon_abm8g_12288
from kicad_agents import display_render_sensirion_shtc3
from kicad_agents import display_render_te_htu21df
from kicad_agents import display_render_issi_is31fl3731_qfls2_tr
from kicad_agents import display_render_psoc_cy8c4146lqi_s422
from kicad_agents import display_render_sunled_3528
from kicad_agents import display_render_sumida_cr54np_470lc
from kicad_agents import display_render_cp2102n_a02_gqfn24r
from kicad_agents import display_render_keystone_5016
from kicad_agents import display_render_abracon_abs25
from kicad_agents import display_render_st_lsm6dsoxtr
from kicad_agents import display_render_mcp73833t_ami_mf
from kicad_agents import display_render_raytac_mdbt50q_1mv2
from kicad_agents import display_render_qt154h2201
from kicad_agents import display_render_st_lis3mdltr
from kicad_agents import display_render_kailh_cpg1511f01s04_1
from kicad_agents import display_render_bourns_3303w_4_103e
from kicad_agents import display_render_nppn101bfld_rc
from kicad_agents import display_render_zed_f9p_02b
from kicad_agents import display_render_molex_47151_0001
from kicad_agents import display_render_prt_11892
from kicad_agents import display_render_fgpmmopa6h
from kicad_agents import display_render_mlt_7525
from kicad_agents import display_render_artemis_wrl_15484
from kicad_agents import display_render_abracon_abm3b_12_000
from kicad_agents import display_render_abracon_abm3b_12_288
from kicad_agents import display_render_abracon_abm3b_16_000
from kicad_agents import display_render_te_2199230_4
from kicad_agents import display_render_ws2812b_2020_v6
from kicad_agents import display_render_xunpu_fpc_05f_18ph20
from kicad_agents import display_render_nr4018t100m
from kicad_agents import display_render_mpl2520s100mwt
from kicad_agents import display_render_amphenol_10103594
from kicad_agents import display_render_re1c002untcl
from kicad_agents import display_render_kls1_202ce_10_t3_b_r
from kicad_agents import (display_render_ftsh_105_01_l_d, display_render_mhpa2121urgbdt,
                          display_render_wurth_65100516121, display_render_cstce16m0v53)

DRAWINGS = {1: display_render_ftsh_105_01_l_d, 2: display_render_mhpa2121urgbdt,
            7: display_render_kls1_202ce_10_t3_b_r,
            79: display_render_te_2041021_4,
            157: display_render_fh34srj_6s_0_5sh_50,
            225: display_render_te_4_1734839_0,
            13: display_render_df40hc_3_0_70ds_0_4v_51,
            279: display_render_sim5320a,
            291: display_render_ds2413p_plus,
            262: display_render_irlb8721pbf,
            254: display_render_tsmp96000tt,
            283: display_render_aps6404l_3sqr_sn,
            294: display_render_gp8403_tc50_ew,
            252: display_render_lm317mabdtg,
            264: display_render_mps2907a_range_200_300,
            265: display_render_nrf52840_qiaa_r,
            269: display_render_tps63060dscr,
            266: display_render_s70ks1281dpbhv020,
            246: display_render_ga1a1s202wp,
            272: display_render_hdc1008ypar,
            290: display_render_ds1841n_plus,
            258: display_render_hmc5883l_t,
            241: display_render_tmp006aiyzfr,
            293: display_render_ens161_blgm,
            286: display_render_bh1750fvi_tr,
            285: display_render_as7341_dlgm,
            288: display_render_bmp580,
            287: display_render_bmp183,
            295: display_render_hts221tr,
            300: display_render_lps33wtr,
            275: display_render_lps35hwtr,
            251: display_render_fxos8700cqr1,
            250: display_render_fxas21002c,
            274: display_render_lis2mdltr,
            259: display_render_lsm303agrtr,
            278: display_render_mpu_9150,
            289: display_render_cp2105_f01_gmr,
            273: display_render_ina3221airgvr,
            270: display_render_bq24074rgtr,
            248: display_render_tssp77038tr,
            249: display_render_as7262_blgt,
            242: display_render_tps62133rgtt,
            239: display_render_attiny10_mahr,
            237: display_render_ug_9664hddag01,
            236: display_render_ug_2832hsweg04,
            277: display_render_mpu_6050,
            240: display_render_mpu_6000,
            231: display_render_icm_20649,
            229: display_render_pic16f1455_i_ml,
            228: display_render_2450at18b100e,
            221: display_render_bmp585,
            219: display_render_ch552p,
            218: display_render_tps65131rger,
            217: display_render_spx29302t5_l_tr,
            216: display_render_r_78e5_0_1_0,
            215: display_render_a4988settr_t,
            210: display_render_ss12d07vg5_087,
            208: display_render_ms580314ba01_50,
            207: display_render_as7331_aqft,
            205: display_render_stm32wb5mmgh6tr,
            204: display_render_lm73100rpwr,
            214: display_render_tssp57038tt1,
            203: display_render_tsop57238tt1,
            202: display_render_ts3usb30rswr,
            199: display_render_ms860702ba01_50,
            198: display_render_m24c02_fmc6tg,
            197: display_render_pt17_21c_l41_tr8,
            195: display_render_mx25r8035fzuil0,
            191: display_render_nx1029x_115,
            185: display_render_mpsa18g,
            188: display_render_mcp2222_i_reb,
            187: display_render_tps63031dskr,
            186: display_render_nrv2012t1r5ngf,
            181: display_render_drv8411arter,
            178: display_render_ysmc0420v_4r7m,
            176: display_render_nc7sz14l6x,
            179: display_render_mmz2012y152bt000,
            173: display_render_te_292303_1,
            171: display_render_mc33926pnbr2,
            170: display_render_drv8811pwpr,
            167: display_render_fsm2jmtr,
            166: display_render_fdma1024nz,
            164: display_render_mpz2012s221at000,
            163: display_render_sht41_ad1b_r2,
            162: display_render_sht30_dis_b2_5ks,
            161: display_render_si1145_a10_gmr,
            160: display_render_rfm95w_915s2,
            158: display_render_l3gd20tr,
            156: display_render_vl6180xv0nr_1,
            155: display_render_tsl25911fn,
            154: display_render_mpm3610gqv_z,
            152: display_render_ft232hq_reel,
            151: display_render_esp32_p4nrw32x,
            150: display_render_veml7700_tt,
            149: display_render_stmpe811qtr,
            148: display_render_mlx90393slw_aba_011_re,
            146: display_render_max3421eehj_plus,
            145: display_render_cc3000mod,
            141: display_render_is31fl3741_qfls4_tr,
            138: display_render_molex_52892_1095,
            140: display_render_cma_4544pf_w,
            133: display_render_tps61030rsar,
            132: display_render_spw2430hr5h_b,
            128: display_render_2500at44m0400e,
            127: display_render_stc31_c_r3,
            126: display_render_sgp40_d_r4,
            125: display_render_sgp30_2_5k,
            124: display_render_in100_q1_r_rc1i,
            123: display_render_fe310_g002,
            122: display_render_as7343_dlgm,
            121: display_render_as3935_bqft,
            118: display_render_tmc6300_la,
            117: display_render_stts22htr,
            115: display_render_mpu_9250,
            113: display_render_vl53l5cxv0gc_1,
            112: display_render_veml6070,
            111: display_render_tps63070rnmr,
            109: display_render_rfd77101,
            108: display_render_mma8452qr1,
            107: display_render_mcp25625_e_ml,
            106: display_render_lps28dfwtr,
            105: display_render_ts3usb221arser,
            104: display_render_tlc5940rhbr,
            103: display_render_stg3856qtr,
            102: display_render_mcp9600_e_mx,
            101: display_render_lsm6dsv16xtr,
            100: display_render_e19_915m30s,
            99: display_render_rb1_125bag1a,
            98: display_render_max30101efd_t,
            96: display_render_mkl02z32vfg4,
            95: display_render_ekmc4607112k,
            92: display_render_cy8c5868lti_lp039,
            93: display_render_mimxrt1062dvj6b,
            85: display_render_sfh_4641_z,
            73: display_render_lm7805ct_nopb,
            81: display_render_tcs34725fn,
            78: display_render_vlc5045t_6r8m,
            76: display_render_dfe252012f_3r3m_p2,
            75: display_render_vlf4012at_2r2m1r5,
            74: display_render_nr5040t6r8m,
            77: display_render_tps61090rsar,
            70: display_render_aonr21307,
            68: display_render_da16200mod_aac4wa32,
            65: display_render_bourns_msmf250,
            63: display_render_ti_tps259573dsgr,
            62: display_render_st_lsm9ds0tr,
            61: display_render_abracon_abm8g_12288,
            59: display_render_sensirion_shtc3,
            58: display_render_te_htu21df,
            54: display_render_issi_is31fl3731_qfls2_tr,
            53: display_render_psoc_cy8c4146lqi_s422,
            52: display_render_sunled_3528,
            51: display_render_sumida_cr54np_470lc,
            50: display_render_cp2102n_a02_gqfn24r,
            48: display_render_keystone_5016,
            45: display_render_abracon_abs25,
            42: display_render_st_lsm6dsoxtr,
            41: display_render_mcp73833t_ami_mf,
            38: display_render_raytac_mdbt50q_1mv2,
            37: display_render_qt154h2201,
            36: display_render_st_lis3mdltr,
            35: display_render_kailh_cpg1511f01s04_1,
            34: display_render_bourns_3303w_4_103e,
            33: display_render_nppn101bfld_rc,
            32: display_render_zed_f9p_02b,
            31: display_render_molex_47151_0001,
            29: display_render_prt_11892,
            28: display_render_fgpmmopa6h,
            26: display_render_mlt_7525,
            25: display_render_artemis_wrl_15484,
            47: display_render_abracon_abm3b_12_000,
            39: display_render_abracon_abm3b_12_288,
            22: display_render_abracon_abm3b_16_000,
            20: display_render_te_2199230_4,
            16: display_render_ws2812b_2020_v6,
            14: display_render_xunpu_fpc_05f_18ph20,
            12: display_render_nr4018t100m,
            10: display_render_mpl2520s100mwt,
            8: display_render_amphenol_10103594,
            9: display_render_re1c002untcl,
            3: display_render_wurth_65100516121, 5: display_render_cstce16m0v53}

PARTS = {
    1: ("FTSH-105-01-L-D", "", 1),
    2: ("MHPA2121URGBDT", "", 2),
    3: ("65100516121", "", 1),
    4: ("BZT52C3V6S-7-F", "W4", 2),
    5: ("CSTCE16M0V53-R0", "", 7),
    6: ("CSTCE8M00G52-R0", "80", 1),
    7: ("KLS1-202CE-10-T3-B-R", "", 3),
    8: ("10103594-0001LF", "", 1),
    9: ("RE1C002UNTCL", "QR", 1),
    10: ("MPL2520S100MWT", "", 1),
    11: ("MIC5219-3.3YM5-TR", "LG33", 2),
    12: ("NR4018T100M", "", 3),
    13: ("DF40HC(3.0)-70DS-0.4V(51)", "", 6),
    14: ("FPC-05F-18PH20", "", 1),
    15: ("9774025151R", "", 1),
    16: ("WS2812B-2020-V6", "", 2),
    17: ("PESD1CAN,215", "AN", 2),
    18: ("EEEFK1E470P", "47\nE FK.", 47),
    19: ("WS2812", "", 2),
    20: ("2199230-4", "E", 1),
    21: ("W25Q128JVPIM", "25Q128JVPM", 100),
    22: ("ABM3B-16.000MHZ-B2-T", "16.000", 2),
    23: ("CSTCE12M0G52-R0", "Z0", 1),
    24: ("DRV5053VAQDBZR", "1M42", 18),
    25: ("WRL-15484", "SparkFun Electronics\nFCC ID: 2ASW8-ART3MIS\nIC: 25186-ART3MIS\nModel: ArtemisV1", 4),
    26: ("MLT-7525", "", 4),
    27: ("TXM12M0004252FBCEO00T", "12 MHz", 2),
    28: ("FGPMMOPA6H", "GTPA013", 1),
    29: ("PRT-11892", "", 1),
    30: ("AP7312-1833W6-7", "CBR", 15),
    31: ("47151-0001", "", 1),
    32: ("ZED-F9P-02B", "ZED-F9P-02B-00", 21),
    33: ("NPPN101BFLD-RC", "", 1),
    34: ("3303W-4-103E", "14", 2),
    35: ("CPG1511F01S04-1", "Kailh", 1),
    36: ("LIS3MDLTR", "M\nD\nL", 31),
    37: ("QT154H2201", "", 14),
    38: ("MDBT50Q-1MV2", "Raytac Corporation\nFCC ID: SH6MDBT50Q\nIC: 8017A-MDBT50Q\nModel No.: MDBT50Q", 21),
    39: ("ABM3B-12.288MHZ-B2-T", "12.288", 2),
    40: ("X322526MMB4SI", "26 MHz", 1),
    41: ("MCP73833T-AMI/MF", "AAAA", 23),
    42: ("LSM6DSOXTR", "S4", 175),
    43: ("VS1000D-L", "VS1000D", 12),
    44: ("TYPE-C-31-M-12", "", 1),
    45: ("ABS25-32.768KHZ-T", "32", 2),
    46: ("X201624MMB4SI", "24 MHz", 1),
    47: ("ABM3B-12.000MHZ-B2-T", "12.000", 2),
    48: ("5016", "", 1),
    49: ("Z0103MN5AA4", "Z3M", 11),
    50: ("CP2102N-A02-GQFN24R", "CP2102N", 40),
    51: ("CR54NP-470LC", "470", 2),
    52: ("XZM2CRKM2DGFBB45SCCB", "", 1),
    53: ("CY8C4146LQI-S422", "CY8C414\n6LQI-S42\n2", 52),
    54: ("IS31FL3731-QFLS2-TR", "3731", 21),
    55: ("ZXMP6A13FTA", "7P6", 1),
    56: ("SIL2308-TP", "2038", 1),
    57: ("BAS70-05,215", "75", 6),
    58: ("HPP845E131R1", "HTU21\nD", 19),
    59: ("SHTC3-TR-2.5KS", "SHTC3", 9),
    60: ("R2016-40.000-10-F-1010-TR-NS1", "R160", 3),
    61: ("ABM8G-12.288MHZ-4Y-T3", "12.2", 2),
    62: ("LSM9DS0TR", "9S0", 72),
    63: ("TPS259573DSGR", "ES73", 40),
    64: ("LP5907MFX-2.8/NOPB", "LLYB", 21),
    65: ("MF-MSMF250/16X-2", "C", 4),
    66: ("X201625MOB4SI", "25 MHz", 1),
    67: ("STM32F405RGT6", "STM32F405\nRGT6", 39),
    68: ("DA16200MOD-AAC4WA32", "M/N : DA16200MOD-AAC4WA32", 17),
    69: ("STLQ015M33R", "1533", 15),
    70: ("AONR21307", "21307", 1),
    71: ("TLV74315PDBVR", "1DCT", 26),
    72: ("TLV74328PDBVR", "1DFT", 27),
    73: ("LM7805CT/NOPB", "LM340T5\n7805 P+", 23),
    74: ("NR5040T6R8M", "", 1),
    75: ("VLF4012AT-2R2M1R5", "2R2", 1),
    76: ("DFE252012F-3R3M=P2", "", 1),
    77: ("TPS61090RSAR", "TPS6\n1090", 22),
    78: ("VLC5045T-6R8M", "6R8", 1),
    79: ("2041021-4", "", 2),
    80: ("BAT54T1G", "SB", 1),
    81: ("TCS34725FN", "", 30),
    82: ("NCP1402SN33T1G", "DAG", 17),
    83: ("CUS520,H3F", "RA", 2),
    84: ("TFP401APZP", "TFP401APZP", 28),
    85: ("SFH 4641-Z", "", 10),
    86: ("QRE1113GR", "", 8),
    87: ("IRLML2246TRPBF", "Y", 8),
    88: ("SK34A", "", 4),
    89: ("T491B106K020AT", "106\n20", 17),
    90: ("PIC16F1823-I/ST", "F1823IST", 394),
    91: ("AP7347DQ-33W5-7", "J7MQ", 13),
    92: ("CY8C5868LTI-LP039", "", 131),
    93: ("MIMXRT1062DVJ6B", "MIMXRT1062\nDVJ6B", 91),
    94: ("MK22FN128VLH10", "MK22FN128\nVLH10", 64),
    95: ("EKMC4607112K", "", 1),
    96: ("MKL02Z32VFG4", "M2T5", 42),
    97: ("AT97SC3204T-X2A1B-10", "AT97SC3204T", 1),
    98: ("MAX30101EFD+T", "", 9),
    99: ("RB1-125BAG1A", "UDE", 2),
    100: ("E19-915M30S", "E19 915M30S   EBYTE\nManufacturer: EBYTE\nFCC ID: 2ALPH-E19", 6),
    101: ("LSM6DSV16XTR", "", 175),
    102: ("MCP9600-E/MX", "MCP9600\nE/MX", 41),
    103: ("STG3856QTR", "", 10),
    104: ("TLC5940RHBR", "TLC\n5940", 28),
    105: ("TS3USB221ARSER", "LH7", 20),
    106: ("LPS28DFWTR", "", 42),
    107: ("MCP25625-E/ML", "MCP25625\nE/ML", 79),
    108: ("MMA8452QR1", "8452", 50),
    109: ("RFD77101", "RF DIGITAL\nRFD77101", 13),
    110: ("TPS61040DBVR", "PHOI", 22),
    111: ("TPS63070RNMR", "3070", 34),
    112: ("VEML6070", "", 9),
    113: ("VL53L5CXV0GC/1", "", 24),
    114: ("MCP2551-I/SN", "MCP2551I\nSN", 15),
    115: ("MPU-9250", "MP92", 40),
    116: ("NAU7802SGI TR", "NAU7802SGI", 38),
    117: ("STTS22HTR", "", 21),
    118: ("TMC6300-LA", "6300", 19),
    119: ("TPA6111A2DR", "6111A2", 20),
    120: ("TPL5110DDCR", "ZALX", 20),
    121: ("AS3935-BQFT", "AS3935", 38),
    122: ("AS7343-DLGM", "", 52),
    123: ("FE310-G002", "", 19),
    124: ("IN100-Q1-R-RC1I", "IN100", 47),
    125: ("SGP30-2.5k", "SGP30", 13),
    126: ("SGP40-D-R4", "SGP40", 15),
    127: ("STC31-C-R3", "STC31\nC", 21),
    128: ("2500AT44M0400E", "", 1),
    129: ("MCP4725A1T-E/CH", "AP", 43),
    130: ("TLV320DAC3100IRHBR", "DAC3100", 103),
    131: ("NCP115ASN330T2G", "QAK", 16),
    132: ("SPW2430HR5H-B", "S", 7),
    133: ("TPS61030RSAR", "TPS6\n1030", 20),
    134: ("W25Q64JVSSIQ", "winbond\n25Q64JVSIQ", 76),
    135: ("ATSHA204-TSU-T", "", 72),
    136: ("DRV2605LDGSR", "05L", 65),
    137: ("LMV358IDGKR", "R5R", 25),
    138: ("52892-1095", "", 1),
    139: ("MCP23017-E/SS", "MCP23017\nE/SS", 26),
    140: ("CMA-4544PF-W", "", 1),
    141: ("IS31FL3741-QFLS4-TR", "3741", 20),
    142: ("MCP9808-E/MS", "9808E", 37),
    143: ("SM06B-GHS-TB(LF)(SN)", "", 2),
    144: ("UDA1334ATS", "1334A", 17),
    145: ("CC3000MOD", "CC3000MOD", 11),
    146: ("MAX3421EEHJ+", "3421E", 1),
    147: ("MAX4866LEUT-T", "ABVQ", 1),
    148: ("MLX90393SLW-ABA-011-RE", "393A", 38),
    149: ("STMPE811QTR", "811C", 59),
    150: ("VEML7700-TT", "", 8),
    151: ("ESP32-P4NRW32X", "ESP32-P4", 93),
    152: ("FT232HQ-REEL", "FT232HQ", 59),
    153: ("FT245RL-REEL", "FT245RL", 29),
    154: ("MPM3610GQV-Z", "MP\n3610\nM", 2),
    155: ("TSL25911FN", "", 25),
    156: ("VL6180XV0NR/1", "", 81),
    157: ("FH34SRJ-6S-0.5SH(50)", "", 3),
    158: ("L3GD20TR", "AGD2", 42),
    159: ("LT1302CN8-5#PBF", "LT1302\nCN8-5", 2),
    160: ("RFM95W-915S2", "H\nRF96", 120),
    161: ("SI1145-A10-GMR", "", 63),
    162: ("SHT30-DIS-B2.5KS", "SHT30\nDI", 16),
    163: ("SHT41-AD1B-R2", "SH41\nAD1", 16),
    164: ("MPZ2012S221AT000", "", 6),
    165: ("CD74HC4067SM96", "HP4067", 16),
    166: ("FDMA1024NZ", "024", 1),
    167: ("FSM2JMTR", "", 1),
    168: ("DMG3406L-7", "N36", 1),
    169: ("INA240A1DR", "I240A1", 26),
    170: ("DRV8811PWPR", "DRV8811", 25),
    171: ("MC33926PNBR2", "MC33926", 19),
    172: ("IRLML2060TRPBF", "N", 8),
    173: ("292303-1", "", 1),
    174: ("SN74AUP1T04DCKR", "6CF", 9),
    175: ("MSGEQ7N", "MSGEQ7", 2),
    176: ("NC7SZ14L6X", "B6", 1),
    177: ("ZLLS500TA", "L05", 1),
    178: ("YSMC0420V-4R7M", "4R7", 1),
    179: ("MMZ2012Y152BT000", "", 6),
    180: ("MIC5219-3.0YM5-TR", "LG30", 2),
    181: ("DRV8411ARTER", "8411A", 42),
    182: ("PMEG3050EP,115", "A7", 2),
    183: ("BC847B,215", "1F", 2),
    184: ("CUS05S40,H3F(T", "7A", 2),
    185: ("MPSA18G", "", 2),
    186: ("NRV2012T1R5NGF", "", 3),
    187: ("TPS63031DSKR", "CEF", 19),
    188: ("MCP2222-I/REB", "MCP2222", 100),
    189: ("MAX3232CUE+", "MAX3232\nCUE", 15),
    190: ("MAX3243CAI+", "", 1),
    191: ("NX1029X,115", "AD", 2),
    192: ("BAV70S,115", "A4", 2),
    193: ("PCF8591T/2,512", "PCF8591T", 2),
    194: ("X201632MMB4SI", "32 MHz", 1),
    195: ("MX25R8035FZUIL0", "", 89),
    196: ("SN74LVC1G32DCKR", "CG5", 20),
    197: ("PT17-21C/L41/TR8", "", 2),
    198: ("M24C02-FMC6TG", "4AFT", 36),
    199: ("MS860702BA01-50", "MEAS\n8607", 19),
    200: ("SN74LVC1G139DCTR", "C39", 14),
    201: ("SPX3819M5-L-5-0", "M3", 4),
    202: ("TS3USB30RSWR", "L67", 18),
    203: ("TSOP57238TT1", "528", 6),
    204: ("LM73100RPWR", "2AEH", 46),
    205: ("STM32WB5MMGH6TR", "32WB5M\nMGH6", 23),
    206: ("WTV020SD-20SS", "WTV020SD-20SS", 18),
    207: ("AS7331-AQFT", "", 65),
    208: ("MS580314BA01-50", "", 14),
    209: ("SN74HC590ADR", "HC590A", 11),
    210: ("SS12D07VG5 087", "", 1),
    211: ("ST25DV64KC-IE6S3", "DV6DERC", 161),
    212: ("WS2811", "WORLDSEMI\nWS2811", 6),
    213: ("TPS563201DDCR", "3201", 20),
    214: ("TSSP57038TT1", "508", 5),
    215: ("A4988SETTR-T", "4988ET", 19),
    216: ("R-78E5.0-1.0", "", 4),
    217: ("SPX29302T5-L/TR", "29302T5", 4),
    218: ("TPS65131RGER", "TPS6\n5131", 31),
    219: ("CH552P", "552P", 51),
    220: ("ADG729BRUZ", "ADG729\nBRUZ", 13),
    221: ("BMP585", "", 63),
    222: ("MT3608", "B628", 2),
    223: ("MB85RC256VPF-G-JNERE2", "RC256V", 24),
    224: ("MB85RS64VPNF-G-JNERE1", "RS64V", 22),
    225: ("4-1734839-0", "", 1),
    226: ("LM4040AIM3-2.0/NOPB", "RJA", 53),
    227: ("LM4040AIM3-4.1/NOPB", "R4A", 55),
    228: ("2450AT18B100E", "", 1),
    229: ("PIC16F1455-I/ML", "PIC16\nF1455\nI/ML", 377),
    230: ("AT25SF041-SSHD-B", "25SF041\nSSHD", 40),
    231: ("ICM-20649", "IC2649", 86),
    232: ("LM3671MF-3.3/NOPB", "SJEB", 25),
    233: ("MIC5504-3.3YM5-TR", "WXS", 2),
    234: ("SPX3819M5-L-1-2/TR", "A4", 4),
    235: ("SPX3819M5-L-1-8/TR", "G3", 4),
    236: ("UG-2832HSWEG04", "", 7),
    237: ("UG-9664HDDAG01", "", 6),
    238: ("ATMEGA48V-10PU", "ATMEGA48V-10PU", 364),
    239: ("ATTINY10-MAHR", "T10", 13),
    240: ("MPU-6000", "InvenSense\nMPU-6000", 51),
    241: ("TMP006AIYZFR", "TMP006", 33),
    242: ("TPS62133RGTT", "QVZ", 33),
    243: ("APX803S-29SA-7", "V7", 7),
    244: ("ATTINY25-20PU", "20U\nTINY25", 11),
    245: ("EMC2101-ACZL-TR", "2101", 41),
    246: ("GA1A1S202WP", "", 6),
    247: ("TCAN1051HGVDR", "1051V", 32),
    248: ("TSSP77038TR", "", 5),
    249: ("AS7262-BLGT", "", 36),
    250: ("FXAS21002C", "263\nF2102", 52),
    251: ("FXOS8700CQR1", "", 105),
    252: ("LM317MABDTG", "317ABG", 11),
    253: ("MCP23008-E/SO", "MCP23008\nE/SO", 31),
    254: ("TSMP96000TT", "", 4),
    255: ("BSS138BKSH", "LG", 2),
    256: ("DAC7578SPW", "DAC7578", 48),
    257: ("DS2482S-800+", "DS2482-800", 22),
    258: ("HMC5883L-T", "", 4),
    259: ("LSM303AGRTR", "", 66),
    260: ("MCP2515T-I/SO", "MCP2515\nI/SO", 79),
    261: ("S25FL216K0PMFI041", "FL216KIF", 6),
    262: ("IRLB8721PBF", "IRLB8721", 8),
    263: ("LT1117CST-3.3#PBF", "11173", 2),
    264: ("MPS2907A(RANGE:200-300)", "", 3),
    265: ("NRF52840-QIAA-R", "N52840\nQIAA", 974),
    266: ("S70KS1281DPBHV020", "7KS1281DPHV02", 46),
    267: ("STM8L051F3P6TR", "8L051F3P6", 89),
    268: ("TPS54202DDCR", "4202", 23),
    269: ("TPS63060DSCR", "QUJ", 23),
    270: ("BQ24074RGTR", "BZF", 44),
    271: ("DRV8871DDAR", "8871", 18),
    272: ("HDC1008YPAR", "GK", 23),
    273: ("INA3221AIRGVR", "INA\n3221", 41),
    274: ("LIS2MDLTR", "", 37),
    275: ("LPS35HWTR", "", 44),
    276: ("MCP6001T-I/OT", "AA", 19),
    277: ("MPU-6050", "InvenSense\nMPU-6050", 51),
    278: ("MPU-9150", "InvenSense\nMPU9150", 44),
    279: ("SIM5320A", "SIM5320A", 18),
    280: ("TLVH431AQDBZR", "Y3NS", 25),
    281: ("ADG728BRUZ", "ADG728\nBRUZ", 13),
    282: ("ADP122AUJZ-3.3-R7", "LEF", 21),
    283: ("APS6404L-3SQR-SN", "AP MEMORY\n6404L-3SQR", 5),
    284: ("AS5600-ASOM", "AS5600", 36),
    285: ("AS7341-DLGM", "", 61),
    286: ("BH1750FVI-TR", "A\nA", 14),
    287: ("BMP183", "", 25),
    288: ("BMP580", "A", 69),
    289: ("CP2105-F01-GMR", "SIL\n2105", 10),
    290: ("DS1841N+", "1841", 1),
    291: ("DS2413P+", "DS +\n2413", 1),
    292: ("DS3502U+", "DS3502", 10),
    293: ("ENS161-BLGM", "161", 43),
    294: ("GP8403-TC50-EW", "GP8403", 11),
    295: ("HTS221TR", "", 29),
    296: ("INA237AIDGSR", "237I", 36),
    297: ("INA260AIPWR", "I260AI", 31),
    298: ("LM339D", "LM339", 29),
    299: ("LM339PWR", "L339", 30),
    300: ("LPS33WTR", "", 48),
}


# Retain a single guide rank even where the boards require different order codes.
ADDITIONAL_ORDERS = {82: [("NCP1402SN50T1G", "DAH", 17)]}


def variants(rank):
    orders = [PARTS[rank], *ADDITIONAL_ORDERS.get(rank, [])]
    for index, order in enumerate(orders):
        suffix = chr(97 + index) if len(orders) > 1 else ""
        yield f"{rank:03}{suffix}", order


def check(selected=None):
    recipes = json.loads(RECIPES.read_bytes())
    cases = ((rank, key, spec) for rank in selected or PARTS for key, spec in variants(rank))
    for rank, folder_key, (order, mark, page) in cases:
        key, = [k for k, r in recipes.items() if r.get("represented_mpn") == order]
        r = recipes[key]
        if rank == 11 and (r["marking"].get("underline_prefix") != 2
                           or r["marking"].get("rotation_degrees") != 90):
            raise ValueError("Check the MIC5219 lead-free LG prefix and pin 1 orientation")
        evidence = r["marking"]["evidence"]
        if rank == 44:
            from kicad_agents import display_model_usb_c_hro as model
            from kicad_agents import display_render_usb_c_hro_queue as queue
            from kicad_agents.display_render_studio import studio_for_recipe
            from kicad_agents.display_render import STUDIO
            if (key != queue.PART or queue.prepare(recipes) != r or page != 1
                    or r["marking"]["text"] != mark
                    or studio_for_recipe(json.loads(STUDIO.read_bytes()), r) is None):
                raise ValueError("HRO drawing, marking review or studio recipe changed")
            _, lower, upper, counts = model.build()
            print(f"{key}: bounds {(upper-lower).tolist()} mm, {counts}")
            continue
        source = ROOT / "config/zcode_part_details" / key
        if (r["marking"]["text"] != mark or evidence.get("page") != page
                or ROOT / evidence["file"] != source / "datsheet.pdf"
                or ROOT / evidence["source_record"] != source / "working.yaml"
                or not (source / "working.yaml").is_file()):
            raise ValueError(f"Rank {rank} has inconsistent marking evidence")
        part = yaml.safe_load((source / "working.yaml").read_bytes())
        document = (source / "datsheet.pdf").read_bytes()
        if hashlib.sha256(document).hexdigest() != evidence["sha256"]:
            raise ValueError(f"Rank {rank} datasheet content changed")
        if part["part_number_manufacturer"] != order or part["manufacturer"] != r["represented_manufacturer"]:
            raise ValueError(f"Rank {rank} order or manufacturer differs")
        folder = HERE / "evidence" / folder_key
        if rank in ADDITIONAL_ORDERS and not folder.is_dir():
            raise ValueError(f"Missing variant evidence for {order}")
        if folder.exists():
            meta = json.loads((folder / "datasheet.json").read_bytes())
            if (meta.get("document_order", meta["heading"]) != order or meta["listing"] != part["product_url"]
                    or meta["source_url"] != part["datasheet_url"] or meta["sha256"] != evidence["sha256"]):
                raise ValueError(f"Rank {rank} provenance mismatch")
        dims = part.get("dimensions_mm", {})
        if "maximum_height" in dims and "peg_length" not in dims:
            model = r["model"]
            height = model["expected_bounds_mm"][2] * model.get("display_scale_xyz", [1, 1, 1])[2]
            if height > dims["maximum_height"] + 1e-5:
                raise ValueError(f"Rank {rank} exceeds maximum height after scaling")
        if rank == 7:
            rejected = hashlib.sha256((folder / "rejected.pdf").read_bytes()).hexdigest()
            if (rejected != "6855a81af7963e46977a7f0eddad09c7ee6d7c0a05f484d1545740694b078a3c"
                    or rejected != json.loads((folder / "rejected.json").read_bytes())["sha256"]
                    or not part["datasheet_url"].endswith("L-KLS1-202CE.pdf")
                    or "HOLD ASSEMBLY" not in part["drawing_handoff"]["assembly"]):
                raise ValueError("Check the posted SMT header against the KLS T3 drawing")
        if rank == 147:
            outline = json.loads((folder / "outline.json").read_bytes())
            if (outline["sha256"] != hashlib.sha256((folder / "outline.pdf").read_bytes()).hexdigest()
                    or outline["source_url"] != part["drawing_handoff"]["outline_source"]
                    or "21-0058" not in outline["heading"]
                    or r["marking"]["rotation_degrees"] != 270):
                raise ValueError("Verify MAX4866 U6-1 dimensions and top mark direction")
        if rank in (188, 195):
            record = json.loads((folder / "marking.json").read_bytes())
            expected_policy = "illustrative_literal" if rank == 188 else "unmarked_illustration"
            if (record["source_url"] not in part["drawing_handoff"]["marking"]
                    or r["marking"]["policy"] != expected_policy):
                raise ValueError(f"Recheck rank {rank} marking evidence")
        if rank == 206:
            # The WTV020-SD family manual describes the 20S. Only the photos support 20SS.
            photo, = (x for x in json.loads((HERE / "orientation.json").read_bytes()) if x["rank"] == rank)
            if (evidence["sha256"] != "f9fa73c0aba4407628892135c76b8c172e2fe7976db3db57f2d512451f985f70"
                    or r["model"]["sha256"] != "c9a01a276d0b4d9561efd58f2fcee56f52c1b6ab464ea7a0380cab4e87a924e6"
                    or photo["order"] != order or photo["image_source"] not in evidence["rule"]
                    or r["marking"]["policy"] != "illustrative_literal"
                    or r["marking"]["rotation_degrees"] != photo["rotation_degrees"]
                    or part["kicad"]["machine_solder"] != "Package_SO:SSOP-20_5.3x7.2mm_P0.65mm"
                    or "HOLD ASSEMBLY" not in part["drawing_handoff"]["assembly"]):
                raise ValueError("Recheck the 20SS photo, package and 20S family evidence")
        if rank == 97:
            # The alternate listings both serve the LPC summary, not the TWI addendum.
            rejected = hashlib.sha256((folder / "rejected.pdf").read_bytes()).hexdigest()
            for stem in ("alternate", "rejected"):
                record = json.loads((folder / (stem + ".json")).read_bytes())
                if rejected != record["sha256"] or rejected == evidence["sha256"]:
                    raise ValueError("Inconsistent LPC rejection record")
            if (evidence["sha256"] != "2d5e36555a0b46b1a8b59bdd4ea5e7bd6cbc028ed66a08dd374290fbf946b14b"
                    or r["marking"]["policy"] != "illustrative_literal"
                    or "61df5fb45f757caadda5826c42e4.xl.png" not in part["drawing_handoff"]["marking"]
                    or "HOLD ASSEMBLY" not in part["drawing_handoff"]["assembly"]):
                raise ValueError("Recheck TWI ordering and marking evidence")
        if rank == 70:
            for stem, field in (("marking", "marking_source"), ("outline", "package_reference")):
                sheet = json.loads((folder / (stem + ".json")).read_bytes())
                if (sheet["sha256"] != hashlib.sha256((folder / (stem + ".pdf")).read_bytes()).hexdigest()
                        or sheet["heading"] != order
                        or sheet["source_url"] != part["drawing_handoff"][field]):
                    raise ValueError(f"Rank 70 {stem} evidence differs")
        if rank == 29:
            # SparkFun supplied a JPEG, preserved verbatim in the PDF container.
            if meta["original_sha256"] != hashlib.sha256(
                    document[document.index(b"\xff\xd8\xff"):document.rindex(b"\xff\xd9") + 2]).hexdigest():
                raise ValueError("Battery retainer source image changed")
        if rank == 225:
            panel = json.loads((folder / "panel.json").read_bytes())
            if (hashlib.sha256((folder / "panel.pdf").read_bytes()).hexdigest() != panel["sha256"]
                    or panel["source_url"] != "https://cdn-shop.adafruit.com/product-files/2407/c3003.pdf"
                    or order != "4-1734839-0" or mark):
                raise ValueError("Check connector-only scope and alternate TFT panel evidence")
        if rank == 95:
            if DRAWINGS[rank].model.SIDE_MARKS != ("PaPIRs", "L") or mark:
                raise ValueError("Check the Panasonic side label and clear aperture")
        if rank in (96, 98):
            outline = json.loads((folder / "outline.json").read_bytes())
            if (hashlib.sha256((folder / "outline.pdf").read_bytes()).hexdigest() != outline["sha256"]
                    or outline["source_url"] not in part["datasheet_note"]
                    or outline["heading"] != ("SOT1581-2" if rank == 96 else order)):
                raise ValueError(f"Check the mechanical drawing for {order}")
        if rank == 32:
            manual = json.loads((folder / "layout.json").read_bytes())
            if (hashlib.sha256((folder / "layout.pdf").read_bytes()).hexdigest() != manual["sha256"]
                    or manual["source_url"] not in part["datasheet_note"]):
                raise ValueError("Check the ZED integration manual")
        if rank == 31:
            for label, heading in (("drawing", order), ("alternate", "HDMI-001 19PCBTP")):
                proof = json.loads((folder / (label + ".json")).read_bytes())
                sha = hashlib.sha256((folder / (label + ".pdf")).read_bytes()).hexdigest()
                if proof["sha256"] != sha or proof["heading"] != heading:
                    raise ValueError("Check the HDMI " + label + " evidence")
        if rank == 14:
            original = (folder / "original.pdf").read_bytes()
            pointer = b"/Prev 299779"
            if (hashlib.sha256(original).hexdigest() != meta["original_sha256"]
                    or original.count(pointer) != 1
                    or original.replace(pointer, b"/Prev 297847") != document):
                raise ValueError("Unexpected change to the FPC drawing or its index repair")
        if rank == 1:
            layout = json.loads((folder / "pcb.json").read_bytes())
            if hashlib.sha256((folder / "pcb.pdf").read_bytes()).hexdigest() != layout["sha256"]:
                raise ValueError("Samtec board drawing changed")
        if "photograph" in evidence:
            photo = json.loads((folder / "photograph.json").read_bytes())
            if photo != evidence["photograph"] or not photo["observed"].startswith(mark):
                raise ValueError(f"Rank {rank} sample photograph differs")
        # Mirror studio texture limits without rasterising a mask in check mode.
        if mark:
            marking = r["marking"]
            scale = r["model"].get("display_scale_xyz", [1, 1, 1])
            x, y, _ = [a*b for a, b in zip(r["model"]["expected_bounds_mm"], scale)]
            w, h = marking["maximum_width_mm"], marking["maximum_height_mm"]
            if "text_regions_mm" in marking:
                from helper.render.studio.textures import marking_regions
                marking_regions(marking, mark, [x, y])
            angle = marking.get("rotation_degrees", 0)
            if angle in (90, 270):
                w, h = h, w
            if (angle not in (0, 90, 180, 270) or not 0 < w <= x * .70 or not 0 < h <= y * .75
                    or w + 2 * abs(marking.get("offset_x_mm", 0)) > x
                    or h + 2 * abs(marking.get("offset_y_mm", 0)) > y):
                raise ValueError(f"Rank {rank} marking exceeds the studio projection area")
        if rank == 80:
            from unittest.mock import patch
            from kicad_agents import display_render_bat54_microdot as bat
            spec = r["model"]["required_adapter"]
            if (bat.PART != key or spec["module"] != bat.__name__.split(".")[-1]
                    or spec["sha256"] != hashlib.sha256(Path(bat.__file__).read_bytes()).hexdigest()):
                raise ValueError("Check the BAT54 Pb-free indicator")
            with patch.object(bat.renderer, 'load_coloured_step', bat.load):
                generate(key, check=True, force=True)
        elif rank in DRAWINGS:
            adapter = DRAWINGS[rank]
            if adapter.PART != key:
                raise ValueError(f"Wrong part adapter for rank {rank}")
            adapter.studio.run(adapter.model, adapter.__file__)
        elif r.get("seam_sealed_lid"):
            from kicad_agents.intake_render import _REVIEWED_LED_RENDERERS
            adapter = import_module("kicad_agents." + _REVIEWED_LED_RENDERERS[key])
            if adapter.batch.PART != key:
                raise ValueError("Wrong metal-lid crystal adapter")
            adapter.studio.run(adapter.batch, adapter.__file__)
        else:
            generate(key, check=True, force=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", type=int, nargs="*")
    check(parser.parse_args().ranks)
