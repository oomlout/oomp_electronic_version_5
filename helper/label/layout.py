"""Current-data electronic drawer labels: SVG only, two physical sizes."""

from __future__ import annotations
from functools import lru_cache
import os
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from jinja2 import Environment, StrictUndefined
from PIL import ImageFont
from component_taxonomy import package_token

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = Path("source_file/template_jinja/label_drawer")
FORMATS = {"3x2": (76.2, 50.8, 2), "1_5x1": (38.1, 25.4, 1)}
CONTEXT = "data/label_drawer.yaml"


@lru_cache(maxsize=1)
def font():
    for directory in (
        Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Windows/Fonts",
    ):
        # Windows user-installed fonts retain their download filename.
        for name in ("arialnb.ttf", "Arial Narrow Bold.ttf", "ArialNarrow-Bold.ttf"):
            path = directory / name
            if path.is_file():
                return ImageFont.truetype(str(path), 1000)
    raise RuntimeError(
        "Install Arial Narrow Bold (ARIALNB.TTF) to generate drawer labels with correct spacing."
    )


def width(text, size):
    return font().getlength(str(text)) / 1000 * size


def fit(text, size, available=34.5):
    return round(min(size, available / max(width(text, 1), 0.01)), 4)


def clean(value):
    if value is None or isinstance(value, (dict, list, bool)):
        return ""
    value = str(value).strip()
    if not value or any(
        x in value.lower()
        for x in (
            "see live",
            "see datasheet",
            "not specified",
            "unknown",
            "not available",
        )
    ):
        return ""
    for old, new in [
        ("Ω", "Ohm"),
        ("Ω", "Ohm"),
        ("µ", "u"),
        ("μ", "u"),
        ("±", "+/-"),
        ("+-", "+/-"),
        ("×", "x"),
        ("、", " / "),
        ("℃", " C"),
        # Native SVG generation encodes non-ASCII text before XML escaping.
        # Measure the same readable equivalents that will go to the printer.
        ("°", " deg "),
        ("≤", "<="),
        ("≥", ">="),
        ("–", "-"),
        ("−", "-"),
    ]:
        value = value.replace(old, new)
    value = value.replace("_", " ")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def token(value):
    value = str(value or "")
    replacements = {
        "quarter_watt_through_hole": "THT 1/4 W",
        "through_hole": "THT",
        "surface_mount": "SMD",
        "right_angle": "RA",
        "electrolytic": "Electrolytic",
        "n_channel": "N-channel",
        "p_channel": "P-channel",
        "millimeter": "mm",
        "mega_ohm": "MOhm",
        "kilo_ohm": "kOhm",
        "micro_farad": "uF",
        "nano_farad": "nF",
        "pico_farad": "pF",
        "micro_henry": "uH",
        "nano_henry": "nH",
        "milli_henry": "mH",
        "milliamp": "mA",
        "amp": "A",
        "volt": "V",
        "ohm": "Ohm",
        "mhz": "MHz",
        "khz": "kHz",
        "ghz": "GHz",
        "pf": "pF",
        "inch": "in",
        "pin": "pin",
        "diameter": "dia",
        "tall": "high",
        "aligator": "alligator",
        "operational_amplifier": "op amp",
    }
    # Only collapse decimal runs inside an otherwise numeric quantity.
    value = re.sub(
        r"(?<![\w])([0-9]+)_([0-9]+)(?=_(?:mm|ohm|kilo|mega|pico|nano|micro|volt|amp|mhz|khz|inch))",
        r"\1.\2",
        value,
    )
    for old, new in replacements.items():
        value = re.sub(
            r"(?<![a-zA-Z])" + re.escape(old) + r"(?![a-zA-Z])", lambda _: new, value
        )
    return clean(value)


def quantity(value):
    s = clean(value)
    # Drop only explanatory value-code parentheses, never rating conditions.
    s = re.sub(r"\s*\([^)]*\)\s*$", "", s)
    m = re.fullmatch(r"([0-9.]+)\s*(Ohm|ohm)", s)
    if m:
        n = float(m[1])
        if n >= 1e6:
            return f"{n/1e6:g} MOhm"
        if n >= 1e3:
            return f"{n/1e3:g} kOhm"
        return f"{n:g} Ohm"
    return s


def identifier(part):
    return str(
        part.get("id")
        or "_".join(
            str(part.get(f"taxonomy_{i}", ""))
            for i in range(1, 16)
            if part.get(f"taxonomy_{i}")
        )
    )


@lru_cache(maxsize=1)
def words():
    return (ROOT / TEMPLATES / "bip_39_wordlist.txt").read_text().split()


def bip39(part):
    """Validate both stored forms. Never infer a missing fourth word."""
    text = part.get("bip_39_4_word_space")
    items = part.get("bip_39_4_word_array")
    if text is not None and not isinstance(text, str):
        raise ValueError("Invalid BIP39 phrase")
    if items is not None and not isinstance(items, list):
        raise ValueError("Invalid BIP39 word array")
    if text is not None and items is not None and text.split() != items:
        raise ValueError("Conflicting BIP39 phrase and word array")
    phrase = text.split() if text is not None else items
    if not phrase or len(phrase) != 4 or any(word not in words() for word in phrase):
        raise ValueError("Expected four stored BIP39 words")
    return " ".join(phrase)


def drawing_identity(part):
    """Return the validated four-word phrase and printable six-character Alpha."""
    phrase = bip39(part)
    code = part.get("md5_6_alpha_upper")
    if not isinstance(code, str) or not re.fullmatch("[0-9A-Z]{1,6}", code):
        raise ValueError("Missing or invalid md5_6_alpha_upper")
    if part.get("md5_6_alpha", code.lower()) != code.lower():
        raise ValueError("Conflicting MD5 Alpha fields")
    digest = part.get("md5")
    if digest is not None:
        from oomp_labels import alpha_codes, digest_for

        if not isinstance(digest, str):
            raise ValueError("Invalid MD5 digest")
        if part.get("id") and digest != digest_for(part["id"]):
            raise ValueError("Stored MD5 belongs to a different part ID")
        legacy, printable = alpha_codes(digest)
        if part.get("md5_6_alpha_legacy", legacy) != legacy:
            raise ValueError("Conflicting MD5 Alpha legacy alias")
        entropy = int(digest, 16)
        expected = " ".join(words()[(entropy >> n) & 2047] for n in (117, 106, 95, 84))
        if phrase != expected:
            raise ValueError("BIP39 conflicts with the stored digest")
        if (part.get("taxonomy_2") == "ic" and code == legacy.upper()
                and part.get("md5_6_alpha") == legacy
                and digest == digest_for(part.get("id"))):
            # Older IC refreshes overwrote both printable fields with the lookup
            # alias. Read the full canonical code without modifying that record.
            code = printable.upper()
        if code != printable.upper():
            raise ValueError("MD5 Alpha conflicts with the stored digest")
    if len(code) != 6 or re.fullmatch("[0-9A-F]{6}", code):
        raise ValueError("Expected six uppercase MD5 Alpha characters")
    return phrase, code


def md5_6(part):
    """Printable MD5 Alpha for existing drawing clients."""
    return drawing_identity(part)[1]


def content(part):
    from helper._framework.discovery import registry

    helper, _ = registry().select("label", part)
    if helper is None:
        raise ValueError(f"No label helper for {part.get('id')}")
    return helper.run(part=part)


def wrap_width(text, size, available):
    lines = []
    for word in text.split():
        if lines and width(lines[-1] + " " + word, size) <= available:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def layout(part):
    c = content(part)
    primary = c["primary"]
    hero_size = fit(primary, 6.2)
    if hero_size >= 3.6:
        hero = [dict(text=primary, size=hero_size, y=11.5)]
    else:
        lines = wrap_width(primary, 3.6, 34.5)
        if len(lines) == 1:
            # Long part codes remain intact on one line; never insert ambiguous separators.
            hero = [dict(text=primary, size=hero_size, y=11.5)]
        else:
            split = max(1, len(primary.split()) // 2)
            lines = [
                " ".join(primary.split()[:split]),
                " ".join(primary.split()[split:]),
            ]
            hero = [
                dict(text=v, size=fit(v, 3.6), y=8.6 + i * 3.6)
                for i, v in enumerate(lines)
            ]
    rows = []
    omitted = []
    for value in c["details"]:
        value = clean(value)
        if not value or value in [r["text"] for r in rows]:
            continue
        lines = wrap_width(value, 2.2, 34.5)
        if len(lines) > 2 or len(rows) + len(lines) > 3:
            if len(rows) < 3 and fit(value, 2.2) >= 1.65:
                lines = [value]
            else:
                omitted.append(value)
                continue
        for line in lines:
            rows.append(
                dict(
                    text=line,
                    size=fit(line, 2.3 if not rows else 2.15),
                    y=15.4 + len(rows) * 2.7,
                )
            )
    type_size = fit(c["type"], 2.55, 21.5)
    phrase, code = drawing_identity(part)
    if c["bip39"] != phrase:
        raise ValueError("Label changed the BIP39 phrase")
    code_size = 2.85
    phrase_width = 34.5 - width(code, code_size) - 1.5
    return dict(
        c,
        hero=hero,
        rows=rows,
        omitted_details=omitted,
        type_size=type_size,
        package_size=fit(c["package"], 2.1, 34.5 - width(c["type"], type_size) - 1.2),
        md5_6_alpha_upper=code,
        md5_size=code_size,
        bip39_size=fit(c["bip39"], 2.85, phrase_width),
        full_details="; ".join(c["details"]),
    )


@lru_cache(maxsize=8)
def template(path):
    return Environment(undefined=StrictUndefined).from_string(
        Path(path).read_text(encoding="utf-8")
    )


def render(context, size, root=ROOT):
    drawing_identity({"bip_39_4_word_space": context.get("bip39"),
                      "md5_6_alpha_upper": context.get("md5_6_alpha_upper")})
    svg = template(str(Path(root) / TEMPLATES / f"{size}.svg.j2")).render(
        p={"label_drawer": context}
    )
    ET.fromstring(svg)
    return svg
