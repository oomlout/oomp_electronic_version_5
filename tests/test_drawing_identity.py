"""Validate the common drawing and label identity without writing assets."""
from copy import deepcopy
from xml.etree import ElementTree as ET

import pytest
import yaml

from component_identity import ic_identity_fields
from helper.dimension.a4 import Sheet
from helper.label import layout as labels


def resistor():
    folder = labels.ROOT / "parts/electronic_resistor_0603_10000_ohm"
    return yaml.safe_load((folder/"working.yaml").read_bytes())


def test_known_real_identity():
    p = resistor()
    expected = ("obvious soft minimum domain", "5YJ0QX")
    assert labels.drawing_identity(p) == expected
    p.pop("bip_39_4_word_space")
    assert labels.drawing_identity(p) == expected
    p.pop("bip_39_4_word_array")
    with pytest.raises(ValueError):
        labels.drawing_identity(p)


@pytest.mark.parametrize("changes", [
    {"id": "electronic_resistor_0603_0_ohm"},
    {"md5_6_alpha_upper": None},
    {"md5_6_alpha_upper": "5YJ0Q"},
    {"md5_6_alpha_upper": "5YJ0QXX"},
    {"md5_6_alpha_upper": "5yj0qx"},
    {"md5_6_alpha": "5yj0qz"},
    {"md5_6_alpha_upper": "AA01CD", "md5_6_alpha": "aa01cd"},
    {"md5_6_alpha_upper": "5YJ0QZ", "md5_6_alpha": "5yj0qz"},
    {"md5": "not a digest"},
    {"md5": "0" * 32},
    {"bip_39_4_word_space": "obvious soft minimum"},
    {"bip_39_4_word_space": "obvious soft minimum domain domain"},
    {"bip_39_4_word_array": "obvious soft minimum domain"},
    {"bip_39_4_word_array": ["minimum", "soft", "obvious", "domain"]},
    {"bip_39_4_word_array": None, "bip_39_4_word_space": "obvious soft minimum gas"},
])
def test_reject_bad_labels(changes):
    with pytest.raises(ValueError):
        labels.drawing_identity(dict(resistor(), **changes))


def test_old_ic_alias_only_for_verified_identity():
    uid = "electronic_ic_amplifier_operational_dual_soic_8_example"
    current = dict(ic_identity_fields(uid), id=uid, taxonomy_2="ic")
    alias = current["md5_6_alpha_legacy"]
    historic = dict(current, md5_6_alpha=alias, md5_6_alpha_upper=alias.upper())
    untouched = deepcopy(historic)
    assert labels.drawing_identity(historic) == labels.drawing_identity(current)
    assert historic == untouched
    for bad in [dict(historic, id="different"), dict(historic, taxonomy_2="resistor")]:
        with pytest.raises(ValueError):
            labels.drawing_identity(bad)


@pytest.mark.parametrize("long", [False, True])
def test_physical_output_and_fit(long):
    p = resistor()
    if long:
        # A typography stress fixture with four eight-character BIP39 words.
        p = {k: v for k, v in p.items() if not k.startswith(("md5", "bip_39"))}
        p.update(bip_39_4_word_space="abstract acoustic broccoli business",
                 md5_6_alpha_upper="5YJ0QX")
    phrase, code = labels.drawing_identity(p)
    context = labels.layout(p)
    for size in labels.FORMATS:
        raw = labels.render(context, size)
        assert raw == labels.render(labels.layout(p), size)
        svg = ET.fromstring(raw)
        assert code in svg.find("{*}title").text and phrase in svg.find("{*}title").text
        with pytest.raises(ValueError):
            labels.render(dict(context, md5_6_alpha_upper=None), size)
        words = svg.find(".//*[@id='bip39']")
        alpha = svg.find(".//*[@id='md5-6']")
        assert (words.text, alpha.text) == (phrase, code)
        end = float(words.get("x")) + labels.width(phrase, float(words.get("font-size")))
        start = float(alpha.get("x")) - labels.width(code, float(alpha.get("font-size")))
        assert start - end >= 1.49
    doc = ET.fromstring(Sheet().finish(brand="OOMP", title="Identity", subtitle="test",
                                       scale="1:1", code=code, phrase=phrase, notes=[]))
    texts = {node.text: node for node in doc.findall("{*}text")}
    assert {phrase, code, "MD5 ALPHA", "BIP39"} <= set(texts)
    assert .62 * len(phrase) * float(texts[phrase].get("font-size")) <= 68.01
