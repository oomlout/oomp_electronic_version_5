"""Package outlines verified against the exact order's saved manufacturer PDF.

The catalogue's length and width can describe a body, formed leads, or a
display model (and the axes can be swapped). Use the cited mechanical pages
for these projections. Never infer a pin layout from a footprint or suffix.
"""
from dataclasses import dataclass
from math import cos, isclose, pi, sin

from .model import Profile, fmt, positive


@dataclass(frozen=True)
class Spec:
    family: int
    maker: str
    package: str
    pins: int
    pitch: float | None
    source: str  # PDF page numbers, counting from 1
    sheet: str = ""
    pdf: str = ""


TI = "Texas Instruments"
ON = "onsemi"
ROHM_3 = Spec(11, "ROHM", "sot_23_3", 3, 1.9, "ROHM BD48/49K Rev.008 SSOP3 p. 3")
MM3Z = Spec(12, ON, "sod_323", 2, None, "onsemi MM3Z2V4T1/D Rev.15 pp. 1, 7")
ORDERS = {
    "SN74AHC125DR": Spec(7, TI, "soic_14", 14, 1.27, "TI D0014A p. 25", "D0014A"),
    "ISD1932SYI": Spec(7, "Nuvoton", "soic_28_wide", 28, 1.27, "Nuvoton ISD1900 Rev.1.2 p. 28"),
    "BD48K24G-TL": ROHM_3,
    "BD49K30G-TL": ROHM_3,
    "MM3Z12VT1G": MM3Z,
    "MM3Z3V3T1G": MM3Z,
    "MM3Z5V6T1G": MM3Z,
    "MBR0520LT1G": Spec(12, ON, "sod_123", 2, None, "onsemi MBR0520LT1/D case 425-04 p. 4"),
    "1N5817RLG": Spec(12, ON, "do_41", 2, None, "onsemi 1N5817/D Rev.11 case 59-10 p. 7"),
    "LM386N-1/NOPB": Spec(13, TI, "dip_8", 8, 2.54, "TI P 4040082/E p. 33"),
    "SN7406N": Spec(13, TI, "dip_14", 14, 2.54, "TI N 4040049/E p. 20"),
    "CD4017BE": Spec(13, TI, "dip_16", 16, 2.54, "TI N 4040049/E p. 18"),
    "FQP30N06L": Spec(16, ON, "to_220", 3, 2.54, "onsemi FQP30N06L Rev.C1 fig. 16 p. 8"),
    "LM317TG": Spec(16, ON, "to_220_3", 3, 2.54, "onsemi LM317/D Rev.9 case 221AB-01 p. 12"),
    "IRFP4110PBF": Spec(16, "Infineon Technologies", "to_247ac", 3, 5.46, "Infineon IRFP4110PbF TO-247AC p. 8"),
    "RA8875L3N": Spec(17, "RAiO", "lqfp_100", 100, .5, "RAiO RA8875 v1.9 pp. 173–174"),
    "LPC2148FBD64": Spec(17, "NXP", "lqfp_64", 64, .5, "NXP LPC2148 Rev.5 SOT314-2 p. 40"),
    "STUSB4500QTR": Spec(18, "STMicroelectronics", "qfn_24", 25, .5, "ST DS12499 Rev.5 pp. 31–32 table 23"),
    "AMA3B1KK-KBR-B0": Spec(18, "Ambiq", "bga_81", 81, .5, "Ambiq DS-A3-1p2p0 fig. 106 pp. 830–831"),
    "TSOP38238": Spec(24, "Vishay", "minicast_3", 3, 2.54, "Vishay 82491 p. 7"),
    "MMC5603NJ": Spec(24, "MEMSIC", "wlp_4", 4, .4, "MEMSIC MMC5603NJ Rev.B p. 17"),
}


def _centres(length, count, pitch):
    start = (length - (count - 1) * pitch) / 2
    return [start + i * pitch for i in range(count)]


def _bank(p, count, pitch, width, reach, *, quad=False, upper=None):
    """Symmetric lead banks, or an explicit list of upper lead centres."""
    xs = _centres(p.length, count, pitch)
    for x in xs:
        p.rect(x-width/2, p.width-reach, width, reach, style="metal")
        if quad:  # square bodies only
            for edge in (0, p.length-reach):
                p.rect(edge, x-width/2, reach, width, style="metal")
    for x in xs if upper is None else upper:
        p.rect(x-width/2, 0, width, reach, style="metal")
    p.span = xs[0], xs[-1], f"{count-1} × {fmt(pitch)}"


def _range(limits):
    return "–".join(fmt(n) for n in limits)


def _mid(limits):
    # Only for plotting. When nominals are absent always print the limits.
    return sum(limits) / 2


# Package length, mould width, toe span, pin width, height max, standoff.
# TI DW and Nexperia D both have taxonomy soic_16 but different widths.
DUAL_LIMITS = {
    "D0008A": ((4.81, 5), (3.81, 3.98), (5.8, 6.19), (.31, .51), 1.75, (.11, .25)),
    "D0014A": ((8.55, 8.75), (3.8, 4), (5.8, 6.2), (.31, .51), 1.75, (.1, .25)),
    "DW0016A": ((10.1, 10.5), (7.4, 7.6), (9.97, 10.63), (.31, .51), 2.65, (.1, .3)),
    "DW0020A": ((12.6, 13), (7.4, 7.6), (9.97, 10.63), (.31, .51), 2.65, (.1, .3)),
    "PW0014A": ((4.9, 5.1), (4.3, 4.5), (6.2, 6.6), (.17, .3), 1.2, (.05, .15)),
    "PW0020A": ((6.4, 6.6), (4.3, 4.5), (6.2, 6.6), (.19, .3), 1.2, (.05, .15)),
    "DBZ0003A": ((2.80, 3.04), (1.2, 1.4), (2.10, 2.64), (.30, .5), 1.12, (.01, .1)),
    "DBV0005A": ((2.75, 3.05), (1.45, 1.75), (2.6, 3), (.30, .5), 1.45, (0, .15)),
    "SOT108-1/03": ((8.55, 8.75), (3.8, 4), (5.8, 6.2), (.36, .49), 1.75, (.1, .25)),
    "SOT109-1": ((9.8, 10), (3.8, 4), (5.8, 6.2), (.31, .51), 1.75, (.1, .25)),
    "SOT163-1": ((12.6, 13), (7.4, 7.6), (10, 10.65), (.36, .49), 2.65, (.1, .3)),
    "SOT360-1": ((6.4, 6.6), (4.3, 4.5), (6.2, 6.6), (.19, .3), 1.1, (.05, .15)),
    "SOT402-1": ((4.9, 5.1), (4.3, 4.5), (6.2, 6.6), (.19, .3), 1.2, (.05, .15)),
    "SOT753": ((2.7, 3.1), (1.3, 1.7), (2.5, 3), (.25, .4), 1.1, (.013, .1)),
    "SOT23": ((2.8, 3), (1.2, 1.4), (2.1, 2.5), (.38, .48), 1.1, (0, .1)),
}
DUAL_LIMITS["SOT108-1"] = DUAL_LIMITS["D0014A"]
DUAL_LIMITS["SOT403-1"] = DUAL_LIMITS["SOT402-1"]
DUAL_LIMITS["PW0016A"] = DUAL_LIMITS["PW0014A"]

# Explicit evidence joins. Each code appears in the order information of
# the saved document and shares the cited package outline. Tuple fields are
# order page, outline page and saved PDF SHA-256 prefix. No run-time PDF I/O.
# The older SOT108-1 sheet (/03) has a narrower lead-width interval.
ORDER_PAGES = {
    ("D0008A", TI, "soic_8", 8, 1.27): {
        "INA240A1DR": (26, 32, "e5953569a3dc"),
        "ISO1540DR": (29, 33, "812adf668b29"),
        "NE5532DR": (13, 18, "d9ab074bb64a"),
        "OP07CDR": (14, 20, "eec53e8960c6"),
        "TPA6111A2DR": (20, 25, "1411bebaf62d"),
    },
    ("D0014A", TI, "soic_14", 14, 1.27): {
        "CD74HC30M96": (14, 19, "bc7824dcd0cc"),
        "CD74HC4075M96": (15, 21, "eae437637b71"),
        "CD74HC93M96": (13, 18, "b629d8b2ee81"),
        "CD74HCT00M96": (16, 22, "1a0630bdef32"),
        "CD74HCT74M96": (16, 21, "b68442e945cd"),
        "LM339D": (33, 48, "9789a347a0ca"),
        "SN7406DR": (1, 11, "0795a70eb763"),
        "SN74AHC08DR": (21, 24, "dd54f6022dbd"),
        "SN74F00DR": (4, 15, "0e4492a93c58"),
        "SN74F04DR": (4, 10, "41bef2a3a0ad"),
        "SN74F21DR": (4, 10, "787354da4d28"),
        "SN74F32DR": (5, 11, "31d3296fa24a"),
        "SN74F74DR": (5, 17, "2c2dbfa4db9f"),
        "SN74HC04DR": (19, 22, "88c27f11aa08"),
        "SN74HC10DR": (15, 31, "9eb68e241666"),
        "SN74HC14DR": (19, 22, "0eaa0a53e410"),
        "SN74HC164DR": (19, 25, "5e3a8230a8f0"),
        "SN74HC32DR": (19, 34, "2ee71aa6e50a"),
        "SN74HC74DR": (22, 25, "d1e57133ca40"),
        "SN74HC86DR": (18, 21, "9d07cc826ae3"),
        "SN74HCT00DR": (10, 15, "7d6b31f8dedb"),
        "SN74HCT04DR": (10, 16, "191d987cb9a8"),
        "SN74HCT08DR": (11, 16, "3adc75237d6f"),
        "SN74HCT14DR": (15, 18, "577ed591dd91"),
        "SN74HCT32DR": (10, 15, "13dd0855f1dc"),
        "SN74LS02DR": (9, 17, "f5f14a37c54e"),
        "SN74LS04DR": (2, 28, "88eaa5e7d48b"),
        "SN74LS05DR": (1, 15, "06bfc733a844"),
        "SN74LS08DR": (8, 16, "b17b9ffe2518"),
        "TXB0104D": (1, 39, "9a852f7bcc41"),
    },
    ("DBV0005A", TI, "sot_23_5", 5, .95): {
        "INA169NA/3K": (21, 25, "dbb74b6cdc54"),
        "LM3671MF-3.3/NOPB": (25, 32, "527fd5351bf8"),
        "LMV7219M5/NOPB": (19, 26, "a235b43f905a"),
        "LP5907MFX-2.8/NOPB": (33, 37, "f5deda2f0cd6"),
        "SN74LVC1G66DBVR": (22, 24, "3c735ffb381d"),
        "TLV62569DBVR": (16, 22, "09b7433e9031"),
        "TLV74315PDBVR": (26, 33, "e61668df78ff"),
        "TLV74328PDBVR": (27, 33, "e61668df78ff"),
        "TPS61040DBVR": (22, 29, "9ef4222373e2"),
    },
    ("DBZ0003A", TI, "sot_23", 3, 1.90): {
        "DRV5053VAQDBZR": (18, 22, "d690c220b608"),
    },
    ("DBZ0003A", TI, "sot_23_3", 3, 1.90): {
        "LM4040AIM3-2.0/NOPB": (65, 81, "fc3ca7d9c21d"),
        "LM4040AIM3-4.1/NOPB": (67, 77, "c06c6337438b"),
    },
    ("DW0016A", TI, "soic_16", 16, 1.27): {
        "TCA9534DWR": (31, 36, "17ec84a1fe60"),
    },
    ("DW0020A", TI, "soic_20_300mil", 20, 1.27): {
        "CD74ACT245M96": (15, 25, "d106cc97cdad"),
        "CD74HCT541M96": (13, 23, "51030bc4f84d"),
        "SN74F373DWR": (5, 13, "06a106422603"),
        "SN74F573DWR": (5, 10, "3e8c5339d588"),
        "SN74HC241DWR": (11, 20, "38039f403044"),
        "SN74HC373DWR": (18, 35, "14e811d11688"),
        "SN74HC374DWR": (12, 29, "960d99f599b8"),
        "SN74HC541DWR": (16, 24, "aa3d917b3426"),
        "SN74HCT244DWR": (18, 34, "b56f89788b6d"),
        "SN74HCT573DWR": (11, 17, "a628fd4b7163"),
        "SN74HCT574DWR": (11, 27, "741ea0d0fbeb"),
    },
    ("PW0014A", TI, "tssop_14", 14, .65): {
        "LM339PWR": (33, 41, "9789a347a0ca"),
        "SN74HC00PWR": (20, 36, "aacc4e5e60c1"),
        "SN74HC04PWR": (19, 35, "88c27f11aa08"),
        "SN74HC14PWR": (19, 35, "0eaa0a53e410"),
        "SN74HC20PWR": (15, 27, "2cc1a4be6567"),
        "SN74HC32PWR": (19, 31, "2ee71aa6e50a"),
        "SN74HC74PWR": (22, 38, "d1e57133ca40"),
        "SN74LVTH125PWR": (1, 21, "a5c5f2e086fb"),
        "TPA6138A2PWR": (16, 20, "96f43a5f6b6a"),
    },
    ("PW0016A", TI, "tssop_16", 16, .65): {
        "ADS7830IPWR": (2, 24, "281576c308fe"),
        "CD74HC4046APWR": (1, 28, "047ac408a2e3"),
        "CD74HC4053PWR": (33, 46, "caa5e95b6272"),
        "DAC7578SPW": (48, 53, "384236e44db6"),
        "INA260AIPWR": (31, 34, "b8f619d4cc3d"),
        "SN74AVC4T774PW": (23, 40, "c6dc807dd839"),
        "SN74LV123APWR": (20, 28, "177536726ba5"),
        "TSC2007IPWR": (2, 40, "72add7e558c6"),
        "TSC2046IPWR": (2, 27, "88219477cf1d"),
    },
    ("PW0020A", TI, "tssop_20", 20, .65): {
        "PCM5102APWR": (36, 41, "a522083606b8"),
        "SN74HC244PWR": (22, 39, "96fab8d66e73"),
        "SN74HC273PWR": (17, 30, "952ec843ead4"),
        "SN74HC374PWR": (13, 19, "960d99f599b8"),
        "SN74HC541PWR": (16, 27, "aa3d917b3426"),
        "SN74HC573APWR": (16, 23, "1481ceb629ec"),
        "SN74HCT244PWR": (18, 22, "b56f89788b6d"),
        "SN74HCT245PWR": (18, 28, "f2fc295993cc"),
        "SN74LVCH244APWR": (2, 15, "1ffe77489ac0"),
        "TXB0108PWR": (26, 38, "8f8720b78129"),
    },
    ("SOT108-1", "Nexperia", "soic_14", 14, 1.27): {
        "74AHC14D,118": (1, 11, "4155d1136ca2"),
        "74HC00D,653": (1, 7, "a01759669120"),
        "74HC02D,653": (1, 8, "2773ea732403"),
        "74HC04D,653": (1, 9, "378aac1a6ecb"),
        "74HC05D,118": (1, 8, "8d6999747a1b"),
        "74HC10D,653": (1, 7, "4632d02880fc"),
        "74HC125D,653": (1, 9, "3b5da3a3dcae"),
        "74HC126D,653": (1, 9, "9ba79df1ac62"),
        "74HC132D,653": (1, 11, "f76ea712a3e4"),
        "74HC14D,653": (1, 11, "ab7028cdd8c5"),
        "74HC164D,653": (2, 11, "aa299aaeb852"),
        "74HC21D,653": (1, 7, "1f3696788466"),
        "74HC27D,653": (1, 7, "6996b48ab9e6"),
        "74HC30D,653": (1, 9, "461f481b5001"),
        "74HC32D,653": (1, 7, "4e7b31a6e51a"),
        "74HC393D,653": (1, 10, "42d273f87d2e"),
        "74HC4066D,653": (1, 16, "3fca0cb9e46e"),
        "74HC7014D,118": (1, 8, "caad5139f2ec"),
        "74HC86D,653": (1, 8, "efb3cf17b91f"),
        "74HCT02D,653": (1, 8, "2773ea732403"),
        "74HCT08D,653": (1, 8, "2e7d5aa7437a"),
        "74HCT125D,653": (1, 9, "3b5da3a3dcae"),
        "74HCT132D,653": (1, 11, "f76ea712a3e4"),
        "74HCT14D,653": (1, 11, "ab7028cdd8c5"),
        "74HCT32D,653": (1, 7, "4e7b31a6e51a"),
        "74HCT4066D,118": (1, 16, "3fca0cb9e46e"),
        "74HCT86D,653": (1, 8, "efb3cf17b91f"),
        "74LVC07AD,118": (1, 7, "7e54baea5ee5"),
        "74LVC08AD,118": (1, 7, "d95a840ae04d"),
        "74LVC125AD,118": (1, 8, "6c06513c299d"),
        "74LVC14AD,118": (1, 10, "b324cd3540de"),
        "74LVC74AD,118": (1, 11, "66c1f80f9550"),
    },
    ("SOT108-1/03", "Nexperia", "soic_14", 14, 1.27): {
        "74HC08D,653": (1, 8, "6ef09938e881"),
        "74LVC4066D,112": (1, 15, "b0782c2546a3"),
    },
    ("SOT109-1", "Nexperia", "soic_16", 16, 1.27): {
        "74AHC595D,118": (2, 14, "67d6cf86d0a7"),
        "74HC123D,653": (2, 15, "0b5ba7a32cf4"),
        "74HC138D,653": (1, 10, "645120bc4415"),
        "74HC139D,653": (1, 9, "388b7843cfdd"),
        "74HC157D,653": (1, 10, "74a09a3b77c0"),
        "74HC161D,653": (2, 13, "b34353c771b4"),
        "74HC165D,653": (2, 13, "376fad78107f"),
        "74HC175D,653": (1, 12, "374969b89f1c"),
        "74HC237D,653": (1, 10, "a9d2400e7a0d"),
        "74HC238D,653": (1, 10, "f0f9b99563a0"),
        "74HC257D,653": (1, 11, "9a5ab16a5005"),
        "74HC366D,653": (1, 13, "cf52b906cd27"),
        "74HC4050D,653": (1, 7, "fa6bae8440e3"),
        "74HC4052D,653": (2, 19, "1690fa0bf061"),
        "74HC4053D,653": (2, 21, "2dd05bcd3aaf"),
        "74HC4060D,653": (2, 14, "9d9d4fbd139e"),
        "74HC595D,118": (2, 15, "fa24207e780c"),
        "74HC85D,653": (1, 13, "2c59811dc098"),
        "74HCT123D,653": (2, 15, "0b5ba7a32cf4"),
        "74HCT138D,653": (1, 10, "645120bc4415"),
        "74HCT157D,653": (1, 10, "74a09a3b77c0"),
        "74LVC138AD,118": (1, 9, "5be08e238780"),
        "74LVC157AD,118": (1, 10, "4a4064e30206"),
    },
    ("SOT163-1", "Nexperia", "soic_20_300mil", 20, 1.27): {
        "74HC244D,653": (1, 10, "7d5786046ad3"),
        "74HC245D,653": (1, 10, "ff2562c806a0"),
        "74HC373D,653": (1, 11, "694e57b88d55"),
        "74HC374D,653": (1, 11, "bc22298983ba"),
        "74HC377D,653": (1, 11, "d3e6848eadc3"),
        "74HC573D,653": (1, 11, "2feaa6991e6d"),
        "74HCT244D,653": (1, 10, "7d5786046ad3"),
        "74HCT245D,653": (1, 10, "ff2562c806a0"),
        "74HCT373D,653": (1, 11, "694e57b88d55"),
        "74HCT574D,653": (1, 12, "2cb7f0c355e5"),
        "74LVC245AD,118": (1, 10, "e87a15c19e7c"),
        "74LVC573AD,118": (1, 11, "fc791a4ee5d2"),
        "74LVC574AD,118": (2, 11, "784d28d5db48"),
    },
    ("SOT23", "Nexperia", "sot_23", 3, 1.90): {
        "2N7002,215": (1, 8, "cc9c27545767"),
    },
    ("SOT360-1", "Nexperia", "tssop_20", 20, .65): {
        "74AHC244PW,118": (1, 12, "88158be09d84"),
        "74AHC245PW,118": (1, 12, "ef514139a3ea"),
        "74AHCT245PW,118": (1, 12, "ef514139a3ea"),
        "74HC244PW,118": (1, 11, "7d5786046ad3"),
        "74HC245PW,118": (1, 11, "ff2562c806a0"),
        "74HC541PW,118": (1, 11, "1365fecc10aa"),
        "74HC573PW,118": (1, 12, "2feaa6991e6d"),
        "74HCT245PW,118": (1, 11, "ff2562c806a0"),
        "74LVC244APW,118": (1, 11, "4195257c9108"),
        "74LVC245APW,118": (1, 11, "e87a15c19e7c"),
        "74LVC541APW,118": (1, 10, "33cdbbe38f7b"),
        "74LVC573APW,118": (1, 12, "fc791a4ee5d2"),
    },
    ("SOT402-1", "Nexperia", "tssop_14", 14, .65): {
        "74HC00PW,118": (1, 8, "a01759669120"),
        "74HC125PW,118": (1, 10, "3b5da3a3dcae"),
        "74HC14PW,118": (1, 12, "ab7028cdd8c5"),
        "74HC164PW,118": (2, 12, "aa299aaeb852"),
        "74HC4066PW,118": (1, 17, "3fca0cb9e46e"),
        "74HC74PW,118": (1, 14, "1e4ab9833ba6"),
        "74HCT132PW,118": (1, 12, "f76ea712a3e4"),
        "74HCT14PW,118": (1, 12, "ab7028cdd8c5"),
        "74LVC07APW,118": (1, 8, "7e54baea5ee5"),
        "74LVC08APW,118": (1, 8, "d95a840ae04d"),
        "74LVC125APW,118": (1, 9, "6c06513c299d"),
        "74LVC14APW,118": (1, 11, "b324cd3540de"),
        "74LVC32APW,118": (1, 8, "74c804630352"),
        "74LVC74APW,118": (1, 12, "66c1f80f9550"),
    },
    ("SOT403-1", "Nexperia", "tssop_16", 16, .65): {
        "74HC165PW,118": (2, 14, "376fad78107f"),
        "74HC4050PW,118": (1, 8, "fa6bae8440e3"),
        "74HC4051PW,118": (2, 23, "e5b40e804e4d"),
        "74HC4052PW,118": (2, 20, "1690fa0bf061"),
        "74HC4053PW,118": (2, 22, "2dd05bcd3aaf"),
        "74HC595PW,118": (2, 16, "fa24207e780c"),
        "74LVC138APW,118": (1, 10, "5be08e238780"),
        "74LVC157APW,118": (1, 11, "4a4064e30206"),
    },
    ("SOT753", "Nexperia", "sot_23_5", 5, .95): {
        "74AHC1G07GV,125": (1, 7, "525baaeb73ea"),
        "74AHC1G125GV,125": (1, 10, "821adcc5033b"),
        "74AHC1G14GV,125": (1, 11, "092124c9bc5e"),
        "74LVC1G17GV,125": (2, 11, "3db133d57486"),
    },
}

# Some variants share the same archived datasheet with a different order.
SOURCE_COPIES = {
    "047ac408a2e3": "electronic_ic_clock_management_pll_with_vco_soic_16_texas_instruments_cd74hc4046am96",
    "06a106422603": "electronic_ic_logic_octal_d_type_transparent_latch_soic_20_300mil_nxp_semiconductors_74f373d",
    "0b5ba7a32cf4": "electronic_ic_logic_dual_retriggerable_monostable_multivibrator_soic_16_nexperia_74hc123d_653",
    "0eaa0a53e410": "electronic_ic_logic_hex_schmitt_trigger_inverter_dip_14_texas_instruments_sn74hc14n",
    "1481ceb629ec": "electronic_ic_logic_octal_d_type_transparent_latch_tri_state_dip_20_texas_instruments_sn74hc573an",
    "14e811d11688": "electronic_ic_logic_octal_d_type_transparent_latch_tri_state_dip_20_texas_instruments_sn74hc373n",
    "2773ea732403": "electronic_ic_logic_quad_2_input_nor_gate_soic_14_nexperia_74hc02d_653",
    "2dd05bcd3aaf": "electronic_ic_logic_triple_2_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_74hc4053d_653",
    "2ee71aa6e50a": "electronic_ic_logic_quad_2_input_or_gate_dip_14_texas_instruments_sn74hc32n",
    "2feaa6991e6d": "electronic_ic_logic_octal_d_type_transparent_latch_tri_state_soic_20_300mil_nexperia_74hc573d_653",
    "3b5da3a3dcae": "electronic_ic_logic_quad_bus_buffer_tri_state_soic_14_nexperia_74hc125d_653",
    "3fca0cb9e46e": "electronic_ic_logic_quad_bilateral_analog_switch_soic_14_nexperia_74hc4066d_653",
    "4a4064e30206": "electronic_ic_logic_quad_2_to_1_line_multiplexer_soic_16_nexperia_74lvc157ad_118",
    "4e7b31a6e51a": "electronic_ic_logic_quad_2_input_or_gate_soic_14_nexperia_74hc32d_653",
    "5be08e238780": "electronic_ic_logic_3_to_8_line_decoder_demultiplexer_soic_16_nexperia_74lvc138ad_118",
    "5e3a8230a8f0": "electronic_ic_logic_serial_in_parallel_out_shift_register_dip_14_texas_instruments_sn74hc164n",
    "645120bc4415": "electronic_ic_logic_3_to_8_line_decoder_demultiplexer_soic_16_nexperia_74hc138d_653",
    "66c1f80f9550": "electronic_ic_logic_dual_d_type_flip_flop_set_reset_soic_14_nexperia_74lvc74ad_118",
    "694e57b88d55": "electronic_ic_logic_octal_d_type_transparent_latch_tri_state_soic_20_300mil_nexperia_74hc373d_653",
    "6c06513c299d": "electronic_ic_logic_quad_bus_buffer_tri_state_soic_14_nexperia_74lvc125ad_118",
    "74a09a3b77c0": "electronic_ic_logic_quad_2_to_1_line_multiplexer_soic_16_nexperia_74hc157d_653",
    "7d5786046ad3": "electronic_ic_logic_octal_bus_buffer_tri_state_soic_20_300mil_nexperia_74hc244d_653",
    "7e54baea5ee5": "electronic_ic_logic_hex_buffer_open_collector_soic_14_nexperia_74lvc07ad_118",
    "88c27f11aa08": "electronic_ic_logic_hex_inverter_dip_14_texas_instruments_sn74hc04n",
    "952ec843ead4": "electronic_ic_logic_octal_d_type_flip_flop_dip_20_texas_instruments_sn74hc273n",
    "960d99f599b8": "electronic_ic_logic_octal_d_type_flip_flop_tri_state_dip_20_texas_instruments_sn74hc374n",
    "96fab8d66e73": "electronic_ic_logic_octal_bus_buffer_tri_state_dip_20_texas_instruments_sn74hc244n",
    "9d07cc826ae3": "electronic_ic_logic_quad_2_input_xor_gate_dip_14_texas_instruments_sn74hc86n",
    "9eb68e241666": "electronic_ic_logic_triple_3_input_nand_gate_dip_14_texas_instruments_sn74hc10n",
    "a01759669120": "electronic_ic_logic_quad_2_input_nand_gate_soic_14_nexperia_74hc00d_653",
    "aa299aaeb852": "electronic_ic_logic_serial_in_parallel_out_shift_register_soic_14_nexperia_74hc164d_653",
    "aa3d917b3426": "electronic_ic_logic_octal_bus_buffer_tri_state_soic_20_300mil_texas_instruments_sn74hc541dwr",
    "aacc4e5e60c1": "electronic_ic_logic_quad_2_input_nand_gate_dip_14_texas_instruments_sn74hc00n",
    "ab7028cdd8c5": "electronic_ic_logic_hex_schmitt_trigger_inverter_soic_14_nexperia_74hc14d_653",
    "b324cd3540de": "electronic_ic_logic_hex_schmitt_trigger_inverter_soic_14_nexperia_74lvc14ad_118",
    "b56f89788b6d": "electronic_ic_logic_octal_bus_buffer_tri_state_soic_20_208mil_texas_instruments_sn74hct244nsr",
    "caa5e95b6272": "electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_texas_instruments_cd74hc4052m96",
    "cc9c27545767": "electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002",
    "d1e57133ca40": "electronic_ic_logic_dual_d_type_flip_flop_set_reset_soic_14_texas_instruments_sn74hc74dr",
    "d95a840ae04d": "electronic_ic_logic_quad_2_input_and_gate_soic_14_nexperia_74lvc08ad_118",
    "e87a15c19e7c": "electronic_ic_logic_octal_bus_transceiver_tri_state_soic_20_300mil_nexperia_74lvc245ad_118",
    "efb3cf17b91f": "electronic_ic_logic_quad_2_input_xor_gate_soic_14_nexperia_74hc86d_653",
    "f76ea712a3e4": "electronic_ic_logic_quad_2_input_nand_gate_schmitt_trigger_soic_14_nexperia_74hc132d_653",
    "fa24207e780c": "electronic_ic_logic_serial_in_parallel_out_shift_register_soic_16_nexperia_74hc595d_118",
    "fc791a4ee5d2": "electronic_ic_logic_octal_d_type_transparent_latch_tri_state_soic_20_300mil_nexperia_74lvc573ad_118",
    "ff2562c806a0": "electronic_ic_logic_octal_bus_transceiver_tri_state_soic_20_300mil_nexperia_74hc245d_653",
}


def _index_outlines():
    for (sheet, maker, package, pins, pitch), pages in ORDER_PAGES.items():
        family = 11 if pins in (3, 5) else 7
        brand = "TI" if maker == TI else maker
        for order, (entry, outline, digest) in pages.items():
            if order in ORDERS or sheet not in DUAL_LIMITS:
                raise ValueError(f"Duplicate order or missing drawing for {order}")
            source = f"{brand} {sheet} pp. {entry}, {outline}"
            ORDERS[order] = Spec(family, maker, package, pins, pitch, source, sheet, digest)


_index_outlines()


def _dual(spec, order):
    title = spec.package.upper().replace("_", "-")
    if spec.sheet in DUAL_LIMITS:
        length, mould, span, lead, height, stand = DUAL_LIMITS[spec.sheet]
        p = Profile(title, _mid(length), _mid(span), height)
        body, pin = _mid(mould), _mid(lead)
        p.labels = {"length": _range(length), "width": _range(span),
                    "height": fmt(height)+" MAX"}
        p.rows = [("Body width", _range(mould)), ("Lead width", _range(lead)),
                  ("Standoff", _range(stand))]
        p.note = "Limit midpoints in plan. Lead bends omitted."
        if spec.sheet in ("SOT753", "SOT23"):
            p.labels["height"] = "0.90–1.10"
        if spec.sheet == "SOT23":
            p.rows[-1] = ("Standoff", "0.10 MAX")
        if spec.sheet == "DBV0005A":
            p.labels["height"] = "0.90–1.45"
        if order == "TCA9534DWR":
            p.title += " wide"
    elif spec == ROHM_3:
        p = Profile("SSOP3 / SOT-23-3", 2.92, 2.8, 1.25)
        body, pin = 1.6, .4
        p.labels = {"length": "2.92 ±0.10", "width": "2.80 ±0.15", "height": "1.25 MAX"}
        p.rows = [("Body width", "1.60 ±0.10"), ("Lead width", "0.40 ±0.10"),
                  ("Foot", "0.45 ±0.15")]
        p.note = "Pitch for paired leads. Lead bends omitted."
    elif order == "ISD1932SYI":
        p = Profile(title, 17.93, 10.31, 2.56)
        body, pin = 7.52, .41
        p.rows = [("Body width", "7.52"), ("Lead width", "0.41"),
                  ("Lead stock", "0.22"), ("Height max", "2.64")]
        p.note = "Nominal outline. Lead bends omitted."
    else:
        raise ValueError(f"No dual-row drawing for {order}")
    reach = (p.width-body)/2
    p.rect(0, reach, p.length, body)
    upper = None
    if spec.pins == 5:
        upper = _centres(p.length, 2, 2*spec.pitch)
    elif spec.pins == 3:
        upper = [p.length/2]
    _bank(p, (spec.pins+1)//2, spec.pitch, pin, reach, upper=upper)
    if spec == ROHM_3:
        p.span = (*p.span[:2], "1.90 ±0.10")
    p.rows.append(("Lead count", str(spec.pins)))
    p.plan, p.side = "Top / pin 1 lower left", "Height envelope"
    return p


def _diode(spec):
    if spec.package == "do_41":
        p = Profile("DO-41 / axial rectifier", 5.2, 2.7)
        p.plan = "Body / cathode left"
        p.rect(0, 0, 5.2, 2.7)
        p.rect(.55, .35, 4.1, 2, style="hidden")
        p.line(0, 1.35, 5.2, 1.35, style="axis")
        p.labels = {"length": "5.20 MAX", "width": "Ø2.70 MAX"}
        p.rows = [("Body min", "4.10 × Ø2.00"), ("Wire Ø", "0.71–0.86"),
                  ("Each lead", "25.40 MIN"), ("Ø exclusion", "First 1.27")]
        p.note = "Dashed minimum body. Unformed wires omitted."
        return p
    if spec == MM3Z:
        p = Profile("SOD-323 / case 477", 2.5, 1.25, .9)
        body, lead = 1.7, .32
        p.labels = {"length": "2.50 ±0.20", "width": "1.25 ±0.10", "height": "0.90 ±0.10"}
        p.rows = [("Body length", "1.70 ±0.10")]
    else:
        p = Profile("SOD-123 / case 425", 3.68, 1.6, 1.17)
        body, lead = 2.69, .61
        p.rows = [("Body length", "2.69"), ("Height max", "1.35")]
    reach = (p.length-body)/2
    p.rect(reach, 0, body, p.width)
    for x in (0, reach+body):
        p.rect(x, (p.width-lead)/2, reach, lead, style="metal")
    p.rect(reach, 0, body, p.height-.05, face="side")
    p.line(0, p.height, p.length, p.height, face="side", style="axis")
    p.rows += [("Lead width", fmt(lead)), ("Standoff", "0.05")]
    p.note = "Cathode band position and lead bends omitted."
    p.plan, p.side = "Top / cathode left", "Body above seat"
    return p


def _dip(spec):
    limits = (9.02, 10.16) if spec.pins == 8 else (18.92, 19.69)
    p = Profile(f"PDIP-{spec.pins}", _mid(limits), _mid((7.62, 8.26)), 5.08)
    p.labels = {"length": _range(limits), "width": "7.62–8.26", "height": "5.08 MAX"}
    reach = (p.width-6.35)/2
    p.rect(0, reach, p.length, 6.35)
    _bank(p, spec.pins//2, spec.pitch, _mid((.38, .53)), reach)
    for y in (0, p.width):
        p.line(0, y, p.length, y, style="axis")
    p.rows = [("Body width", "6.10–6.60"), ("Lead width", "0.38–0.53"),
              ("Lead stock", "0.25 NOM"), ("Shoulder", "1.14–1.78"),
              ("Below seat", "3.18 MIN")]
    p.plan, p.side = "Top / pin 1 lower left", "Above seat limit"
    index = "Pin 1 dot" if spec.pins == 8 else "Notch left"
    p.note = f"{index}. Row axes at gauge plane. Limits centred."
    return p


def _power(spec, order):
    if order == "FQP30N06L":
        p = Profile("TO-220 / FQP", 10, 28.78, 4.5)
        tab, head, pin, hole, y = 6.5, 15.7, .8, 3.6, 2.8
        p.labels = {"length": "10.00 ±0.20", "width": "28.78 REF", "height": "4.50 ±0.20"}
        p.rows = [("Bore Ø", "3.60 ±0.10"), ("Top to axis", "2.80 ±0.10"),
                  ("Tab height", "6.50 ±0.20"), ("Mould", "9.20 ±0.20"),
                  ("Lead reach", "13.08 ±0.20")]
        pitch = "2 × 2.54 ±0.20"
        p.note = "Nominal front. Tab stock 1.30 ±0.10. Straight leads."
    else:
        is_247 = order == "IRFP4110PBF"
        if is_247:
            length, depth, thick = (15.29, 15.87), (19.71, 20.70), (4.65, 5.31)
            extent, lead = (14.20, 16.10), (.99, 1.40)
            bore, offset, tab = (3.56, 3.66), (5.31, 5.69), 0
            pitch = "2 × 5.46"
        else:
            length, depth, thick = (9.66, 10.28), (14.48, 15.75), (4.07, 4.82)
            extent, lead = (12.70, 14.27), (.64, .88)
            bore, offset, tab = (3.61, 3.73), (2.54, 3.04), _mid((5.97, 6.47))
            pitch = "2 × (2.42–2.66)"
        head, pin, hole, y = map(_mid, (depth, lead, bore, offset))
        p = Profile("TO-247AC" if is_247 else "TO-220 / 221AB",
                    _mid(length), head + _mid(extent), _mid(thick))
        p.labels = {"length": _range(length), "width": f"{p.width:.2f} REF",
                    "height": _range(thick)}
        p.rows = [("Bore Ø", _range(bore)), ("Top to axis", _range(offset)),
                  ("Head", _range(depth)), ("Lead reach", _range(extent)),
                  ("Lead width", _range(lead)) if is_247 else ("Tab height", "5.97–6.47")]
        p.note = "Limit midpoints. Straight leads. Shoulders omitted."
    if tab:
        p.rect(0, 0, p.length, tab, style="metal")
    p.rect(0, tab, p.length, head-tab)
    x = p.length/2
    p.circle(x, y, hole/2)
    p.line(0, y, p.length, y, style="axis")
    p.line(x, 0, x, head, style="axis")
    xs = _centres(p.length, spec.pins, spec.pitch)
    for x in xs:
        p.rect(x-pin/2, head, pin, p.width-head, style="metal")
    p.span = xs[0], xs[-1], pitch
    p.plan, p.side = "Front / leads down", "Depth"
    return p


def _quad(spec):
    if spec.pins == 25:  # 24 terminations plus exposed pad
        p = Profile("QFN-24 / exposed pad", 4, 4, .9)
        p.labels = {"length": "4.00 ±0.05", "width": "4.00 ±0.05", "height": "0.90 ±0.10"}
        p.rect(0, 0, 4, 4)
        _bank(p, 6, spec.pitch, .25, .4, quad=True)
        p.rect(.65, .65, 2.7, 2.7, style="metal")
        p.rows = [("Exposed pad", "2.70 SQ"), ("Terminal", "0.25 × 0.40"),
                  ("Per edge", "6"), ("Pitch", "0.50 ±0.05")]
        p.plan = "Bottom / pin 1 lower left"
        p.note = "Typical package contacts. Radii and chamfers omitted."
    else:
        p = Profile(f"LQFP-{spec.pins}", 16, 16, 1.6) if spec.pins == 100 else Profile("LQFP-64", 12, 12, 1.6)
        p.labels = {"height": "1.60 MAX"}
        if spec.pins == 100:
            lead, mould, width, stand = .20, "14.00 SQ", "0.20", "0.05–0.15"
        else:
            lead, mould, width, stand = .22, "10.00 ±0.10 SQ", "0.17–0.27", "0.05–0.20"
            p.labels.update(length="12.00 ±0.15", width="12.00 ±0.15")
        p.rect(1, 1, p.length-2, p.width-2)
        n = spec.pins//4
        _bank(p, n, spec.pitch, lead, 1, quad=True)
        corner = (p.length-(n-1)*spec.pitch)/2
        p.rows = [("Body", mould), ("Lead width", width), ("Standoff", stand),
                  ("Per edge", str(n)), ("Toe offset", fmt(corner)+" REF")]
        p.plan = "Top / pin 1 upper left"
        p.note = "Offset from span edge to outer lead axis. No bends."
    p.side = "Height envelope"
    return p


def _balls(spec):
    if spec.pins == 81:
        p = Profile("BGA-81 / full array", 5, 5, .665)
        count, ball, stand = 9, .25, .155
        p.rows = [("Ball Ø", "0.25"), ("Standoff", "0.155"), ("Substrate", "0.21 REF"),
                  ("Mould", "0.30 REF"), ("Height max", "0.80")]
    else:
        p = Profile("WLP-4 / full array", .82, .82, .54)
        count, ball, stand = 2, .22, .14
        p.labels = {"length": "0.82 ±0.03", "width": "0.82 ±0.03", "height": "0.54 REF"}
        p.rows = [("Ball Ø", "0.22 ±0.03"), ("Standoff", "0.14 ±0.03"),
                  ("Body height", "0.40 ±0.03")]
    centres = _centres(p.length, count, spec.pitch)
    p.rect(0, 0, p.length, p.width)
    for x in centres:
        for y in centres:
            p.circle(x, y, ball/2, style="metal")
        # Body masks the portion above the underside of the package.
        p.circle(x, p.height-ball/2, ball/2, face="side", style="metal")
    p.span = centres[0], centres[-1], f"{count-1} × {fmt(spec.pitch)}"
    p.rect(0, 0, p.length, p.height-stand, face="side")
    if spec.pins == 81:
        p.line(0, .30, p.length, .30, face="side")
    p.line(0, p.height, p.length, p.height, face="side", style="axis")
    p.plan = "Bottom / A1 lower left" if spec.pins == 81 else "Bottom / A1 upper right"
    p.side = "Elevation"
    p.note = "Nominal balls. Assembled joint shape excluded."
    return p


def _receiver():
    p = Profile("MINICAST / IR receiver", 5, 6.95, 4.8)
    p.labels = {"width": "6.95 ±0.30"}
    # 8.25 and 5.55 share the shoulder datum. The axis is not
    # dimensioned from the body base. No cut or formed lead assumption.
    y = 8.25-5.55
    p.rect(0, 0, p.length, p.width)
    # An arched lens in front view. Approximate the R2 crown to <0.003 mm.
    p.line(.5, p.width, .5, y)
    p.line(4.5, p.width, 4.5, y)
    for i in range(32):
        a, b = i*pi/32, (i+1)*pi/32
        p.line(2.5+2*cos(a), y-2*sin(a), 2.5+2*cos(b), y-2*sin(b))
    p.line(0, y, p.length, y, style="axis")
    p.line(2.5, 0, 2.5, p.width, style="axis")
    p.rows = [("Lens R", "2.00"), ("Top to axis", "2.70 REF"), ("Pitch", "2.54"),
              ("Untrimmed", "30.50 ±0.50"), ("Lead max", "0.70 × 0.50")]
    p.note = "Body only. Untrimmed height includes leads."
    p.plan, p.side = "Front / optical axis", "Depth envelope"
    return p


def _matches_sheet(spec, part, d):
    """Reject conflicting mechanical inputs, independent of display axes."""
    length, width, span, lead, maximum, _ = DUAL_LIMITS[spec.sheet]
    limits = {
        "body_length": length, "body_width": width, "overall_width": span,
        "overall_width_across_leads": span, "lead_span": span,
        "pin_width": lead, "lead_width": lead,
    }
    for values in (d, part.get("ic_dimensions_mm") or {}, part.get("transistor_dimensions_mm") or {}):
        if not isinstance(values, dict):
            return False
        if any(k.startswith("exposed_pad") for k in values):
            return False
        if values.get("maximum_height", maximum) != maximum:
            return False
        if "height" in values and (not positive(values["height"]) or values["height"] > maximum):
            return False
        if values.get("outer_pin_pitch", spec.pitch) != spec.pitch:
            return False
        half_step = spec.sheet in ("DBZ0003A", "SOT23")
        if values.get("pin_pitch", spec.pitch) not in ((.95, 1.90) if half_step else (spec.pitch,)):
            return False
        for key, (lo, hi) in limits.items():
            value = values.get(key, values.get(key+"_nominal"))
            if value is not None and (not positive(value) or not lo <= value <= hi):
                return False
    return True


def build(group, part, d):
    """Opt in reviewed variants only. Keep conflicting packages unresolved."""
    order = part.get("part_number_manufacturer")
    spec = ORDERS.get(order)
    if not spec or spec.family != group or spec.maker != part.get("manufacturer"):
        return None
    key = {"ic": "taxonomy_5", "diode": "taxonomy_4", "transistor": "taxonomy_3"}
    if spec.package != part.get(key.get(part.get("taxonomy_2"))):
        return None
    if len(part.get("pins") or {}) != spec.pins or part.get("diagram_geometry_unverified"):
        return None
    if not d or d == {"length": 10, "width": 5}:
        return None
    pitches = (spec.pitch, .95) if spec.sheet in ("DBZ0003A", "SOT23") else (spec.pitch,)
    if spec.pitch and any(k in d and not any(isclose(d[k], n) for n in pitches)
                          for k in ("pitch", "pin_pitch", "lead_pitch", "terminal_pitch")):
        return None
    if spec.sheet and not _matches_sheet(spec, part, d):
        return None
    if group in (7, 11):
        p = _dual(spec, order)
    elif group == 12:
        p = _diode(spec)
    elif group == 13:
        p = _dip(spec)
    elif group == 16:
        p = _power(spec, order)
    elif group == 17 or spec.package == "qfn_24":
        p = _quad(spec)
    elif spec.package in ("bga_81", "wlp_4"):
        p = _balls(spec)
    elif order == "TSOP38238":
        p = _receiver()
    else:
        return None
    p.reference = spec.source
    p.sources.update(order=order, manufacturer=spec.maker, package=spec.package,
                     document=spec.source, basis="Manufacturer outline, not PCB geometry")
    if spec.pdf:
        p.sources.update(outline=spec.sheet, evidence_sha256_prefix=spec.pdf)
        if spec.pdf in SOURCE_COPIES:
            p.sources["shared_source_id"] = SOURCE_COPIES[spec.pdf]
    return p
