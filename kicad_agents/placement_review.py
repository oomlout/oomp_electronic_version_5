"""Compare the requirements written on a board with the proposed catalogue choice."""
import re


BEAD = "electronic_ferrite_bead_0603_600_ohm_500_milliamp"
FUSE = "electronic_fuse_1206_resettable"
BAT54W = "electronic_diode_schottky_sod_323_bat54w"
CAPACITOR = "electronic_capacitor_0603_10_micro_farad"


def review_placement(key, component):
    """Return (disposition, requirement, reason) for matches needing attention."""
    if key not in (BEAD, FUSE, BAT54W, CAPACITOR):
        return None
    units = (component.get("schematic") or {}).get("units") or [{}]
    properties = units[0].get("properties") or {}
    pcb = component.get("pcb") or {}
    values = " ".join(str(v or "") for v in (
        pcb.get("value"), properties.get("Value"), properties.get("MPN"),
        properties.get("Manufacturer Part Number"), properties.get("Voltage"),
    )).upper()
    if key == BAT54W:
        other = re.search(r"BAT60A|PMEG4005EJ", values)
        if other:
            return "conflict", other[0], "Check the named diode and its footprint separately from BAT54W."
    if key == CAPACITOR:
        for voltage in re.findall(r"(\d+(?:\.\d+)?)\s*V\b", values):
            if float(voltage) > 10:
                return "conflict", voltage + " V", "Preferred C19702 is rated for 10 V."
    if key == BEAD:
        ohms = [float(v) * (1000 if scale else 1) for v, scale in
                re.findall(r"(\d+(?:\.\d+)?)\s*(K?)(?:Ω|OHMS?|R\b)", values)]
        ohms.extend(float(v) * 1000 for v in re.findall(r"(\d+(?:\.\d+)?)\s*K\b", values))
        amps = [float(v) * (1 if milli else 1000) for v, milli in
                re.findall(r"(\d+(?:\.\d+)?)\s*(M?)A\b", values)]
        for z in ohms:
            if z != 600:
                return "conflict", f"{z:g} Ω", "Check impedance and test frequency against the 600 Ω target."
        if any(current > 500 for current in amps):
            return "conflict", f"{max(amps):g} mA", "Required current exceeds 500 mA."
        if not ohms or not amps:
            return "unverified", "0603 bead", "Confirm impedance, test frequency and current before matching."
    if key == FUSE:
        rating = re.search(r"(\d+(?:\.\d+)?)\s*(M?)A\b", values)
        group = "unspecified" if not rating else f"{float(rating[1]) * (1 if rating[2] else 1000):g} mA"
        return "family", group, "Verify hold and trip currents, temperature and fault voltage separately."
    return None
