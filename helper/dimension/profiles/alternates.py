"""Explicit interpretations of nonstandard dimension fields. No aliases by guess."""
from .model import Profile, fmt


def check(d, **expected):
    for key, value in expected.items():
        if d.get(key) != value:
            raise ValueError(f"Verify alternate dimension {key} against the source")


def maxima(p):
    for key in ("length", "width", "height"):
        value = getattr(p, key)
        if value:
            p.labels[key] = fmt(value) + " MAX"
    return p


def build(group, part, d):
    if not (part.get("drawing_handoff") and d):
        return
    order = part.get("part_number_manufacturer")
    maker = part.get("manufacturer")
    match = (group, maker, order)
    if match == (12, "Vishay", "BAS16WS-E3-08"):
        if d.get("maximum_height") != 1.15:
            raise ValueError("Vishay 85752 p. 3 specifies 1.15 mm maximum height. Review intake.")
        return
    if match == (21, "4UCON Technology", "20329") and part.get("taxonomy_3") == "micro_usb":
        check(d, width=7.5, depth=5.4, lead_pitch=.65, overall_width_reference=8.02)
        p = Profile("Micro USB shell", d["width"], d["depth"], None, "4UCON 20329 Rev A3 p. 1",
                    "Shell before flare. See A–A for vertical datums.")
        p.plan = "Plan / mating edge below"
        p.rows = [("Mouth", "8.02 REF"), ("Contact pitch", "0.65"), ("A–A", "2.55 ±0.10")]
        return p
    if group == 3 and maker == "Sunlord" and order in (
            "SDWL1608C2N2JSTF", "SDWL1608C3N9JSTF", "SDWL2012C33NJSTF"):
        if order.startswith("SDWL1608"):
            case, l, w, h, depth, band, end = "0603", 1.8, 1.12, 1.02, .38, .80, .30
        else:
            case, l, w, h, depth, band, end = "0805", 2.25, 1.73, 1.50, .51, 1.27, .50
        if part.get("taxonomy_3") != case or part.get("taxonomy_2") != "inductor":
            return
        check(d, maximum_length=l, maximum_width=w, maximum_height=h)
        p = maxima(Profile("Wire wound inductor", l, w, h, "Sunlord SDWL-C 2021-05-15 p. 2",
                           "Maximum case. Typical contacts. Winding omitted."))
        p.plan = "Underside"
        p.rect(0, 0, l, w)
        for x in (0, l-end):
            p.rect(x, (w-band)/2, end, band, style="metal")
        p.rows = [("Contact D", fmt(depth)+" TYP"), ("Width E", fmt(band)+" TYP"),
                  ("End F", fmt(end)+" TYP")]
        return p
    if group == 13:
        cases = {
            ("Maxim Integrated","DS1307N+"): (8, 9.91, 7.87, 4.572, "ADI 21-0043 Rev F p. 1 · AB",
                                             [("Body D", "8.84–9.91"), ("E1", "6.10–7.87")]),
            ("Microchip Technology","ATMEGA168P-20PU"): (28, 34.798, 7.493, 4.5724,
                "Microchip DS40002065A p. 424 · 28P3", [("Body D", "34.544–34.798"), ("E1", "7.112–7.493")]),
            ("STMicroelectronics","L293D"): (16, 20., 7.1, None, "ST L293D Powerdip 16 p. 5",
                                           [("End span e3", "17.78"), ("Lead b", "0.50")]),
        }
        if (maker,order) not in cases:
            return
        n,l,w,h,ref,rows = cases[maker,order]
        if part.get("taxonomy_5") != f"dip_{n}" or len(part.get("pins") or {}) != n:
            return
        check(d, maximum_length=l, maximum_width=w, lead_pitch=2.54)
        if h:
            check(d, maximum_height=h)
        p = maxima(Profile("DIP / body limits", l,w,h,ref,
                           "Body only. Leads and mould flash excluded."))
        p.plan = "Body limits"
        p.side = "Seated limit"
        p.rows = rows + [("Lead pitch", "2.54")]
        return p
    if group == 23 and part.get("id") in {
            "electronic_sensor_ultrasonic_receiver_16_mm_diameter_through_hole_10_mm_pitch_tct40_16r_interface",
            "electronic_sensor_ultrasonic_transmitter_16_mm_diameter_through_hole_10_mm_pitch_tct40_16t_interface"}:
        check(d, diameter=16, body_height=12, lead_diameter=1, lead_pitch=10, lead_length=10, height=22)
        p = Profile("Ultrasonic transducer", 16,16,22, "SparkFun TCT40-16-T-R p. 1",
                    "Untrimmed length. Lead polarity unspecified.")
        p.plan = "Underside"
        p.labels["length"] = "Ø16.00"
        p.circle(8,8,8)
        p.rect(0,0,16,12,face="side")
        for x in (3,13):
            p.circle(x,8,.5,style="metal")
            p.rect(x-.5,12,1,10,face="side",style="metal")
        p.span = 3,13,"10.00"
        p.rows = [("Body", "12.00"), ("Lead Ø","1.00"), ("Lead length", "10.00")]
        return p
