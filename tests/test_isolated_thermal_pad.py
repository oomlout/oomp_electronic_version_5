"""A solderable paddle can be electrically isolated by the package specification."""
import pytest
from kicad_agents import cad_custom as cad


@pytest.mark.parametrize("net,kind", [("GND", "power_in"), ("EP", "passive"), ("NC", "no_connect")])
def test_thermal_pin(net, kind):
    cad.check_thermal_pin(["pin", kind, ["name", net]], net)


@pytest.mark.parametrize("net,name,kind", [
    ("NC", "NC", "power_in"), ("NC", "NC", "passive"),
    ("NC", "GND", "no_connect"), ("GND", "NC", "no_connect"),
    ("GND", "GND", "no_connect"), ("GND", "VCC", "power_in"),
    ("GND", "GND", "output"),
])
def test_reject_mismatch(net, name, kind):
    with pytest.raises(ValueError, match="exposed pad"):
        cad.check_thermal_pin(["pin", kind, ["name", name]], net)
