"""Construction-specific projections for passives and emitters."""
import re

from .model import Profile, fmt
from .chips import series, build_chip, ends
from .alternates import check


# Each family is gated on maker, complete order, construction and dimensions.
# Explicit orders are intentional. Several similar cases have different leads.
APPROVALS = {
    2: [("KEMET", "C0402C560J5GACTU", "0402", dict(length=1,width=.5,height=.5,terminal_length=.3))],
    3: [("Murata", "BLM18PG471SN1D", "0603", dict(length=1.6,width=.8,height=.8,termination_length=.4)),
        ("TDK", "MLZ2012M100WT000", "0805", dict(length=2,width=1.25,height=1.25,termination_length=.5))],
    4: [("KYOCERA AVX", "W3A45A(?:100|220|330)KAT2A", "4_x_0603",
         dict(length=3.2,width=1.6,height=1.35,pitch=.76)),
        ("YAGEO", "YC164-JR-07(?:100R|20K|220R|22R|2K2|33R|47K|5K1)L", "4_x_0603_convex",
         dict(length=3.2,width=1.6,height=.6))],
    5: [("YAGEO","CFR-25JB-52-(?:2M|36R)", "quarter_watt_through_hole",
         dict(length=6.3,width=2.4,diameter=2.4,lead_diameter=.55,lead_length=28)),
        ("YAGEO","CFR-12JT-52-330R","sixth_watt_through_hole",
         dict(body_length=3.4,width=1.9,diameter=1.9,lead_diameter=.45,lead_length=28)),
        ("YAGEO","SQP10AJB-1R0","10_watt_through_hole",
         dict(body_length=48,width=9.5,body_height=9,lead_diameter=.8,lead_length=32))],
    10: [("KYOCERA AVX","TAJA106K016RNJ","3216_avx_a",
          dict(length=3.2,width=1.6,height=1.6,termination_width=1.2,termination_length=.8)),
         ("KEMET","T491B(?:106K020|476K010|686K010)AT","3528_kemet_b",
          dict(length=3.5,width=2.8,height=1.9,termination_width=2.2))],
    14: [("Everlight","IR333(?:-A|C/H0/L10)", "5_mm",
          dict(body_height=8.6,flange_diameter=5.9,flange_height=1,lens_diameter=5,lead_pitch=2.54)),
         ("Lumileds","L130-5780001400001","3014",
          dict(body_length=2.8,width=1.4,height=.75,window_length=2.48,window_width=1.15,overall_length_max=3.2))],
    15: [("KEMET","C315C104M5U5TA","2_54_mm_pitch",
          dict(body_length=3.81,body_thickness=2.54,body_height=3.14,lead_pitch=2.54,lead_diameter=.51)),
         ("Nichicon","UFG1H010MDM1TD","5_mm_diameter",
          dict(diameter=5,body_height=11,lead_pitch=2.5,lead_diameter=.6))],
}


def two_end(part, d, order):
    t = d.get("terminal_length") or d.get("termination_length")
    if not (part.get("drawing_handoff") and t and {"length","width"} <= d.keys()):
        return
    family = part["taxonomy_2"]
    references = {
        "C0402C560J5GACTU": "KEMET 0402 C0G p. 1",
        "BLM18PG471SN1D": "Murata JENF243A_0003AN-01 p. 5",
        "MLZ2012M100WT000": "TDK MLZ2012 (20250528) p. 11",
    }
    if order not in references:
        return
    p = Profile(family.replace("_", " ").capitalize(),d["length"],d["width"],d.get("height"),
                references[order],"Metallised ends. No polarity or marking implied.")
    p.rect(0,0,p.length,p.width)
    ends(p,t,False)
    p.span = 0,t,fmt(t)
    body_tol, end_tol = {"C0402C560J5GACTU":(.05,.10), "BLM18PG471SN1D":(.15,.20),
                         "MLZ2012M100WT000":(.20,.30)}[order]
    p.rows = [("L, W, H tol.","±"+fmt(body_tol)),("End length",fmt(t)+" ±"+fmt(end_tol)),
              ("Body gap",fmt(round(p.length-2*t,6))+" REF")]
    if order == "C0402C560J5GACTU":
        p.rows.append(("Gap min","0.30"))
    if d.get("maximum_height"):
        p.rows.append(("Thickness max",fmt(d["maximum_height"])))
    return p


def array(d, order):
    if order.startswith("YC164-JR-"):
        pitch, outer, inner, wrap = .80,.65,.50,.30
        ref = "YAGEO YC/TC V.11 pp. 5–6"
        title = "Convex resistor array"
    elif order.startswith("W3A45A") and d.get("pitch") == .76:
        pitch, outer, inner, wrap = .76,.41,.41,.18
        ref = "KYOCERA AVX 0612 array p. 6"
        title = "Capacitor array"
    else:
        return
    if (d.get("length"), d.get("width")) != (3.2,1.6):
        return
    p = Profile(title,3.2,1.6,d.get("height"),ref,"Eight terminations. Check circuit pairing separately.")
    if order.startswith("W3A"):
        p.labels["height"] = "1.35 MAX"
    else:
        p.labels.update(length="3.20 ±0.15",width="1.60 ±0.15",height="0.60 ±0.10")
    p.rect(0,0,p.length,p.width)
    start = (p.length-3*pitch)/2
    for i, size in enumerate([outer,inner,inner,outer]):
        for y in (0,p.width-wrap):
            p.rect(start+i*pitch-size/2,y,size,wrap,style="metal")
    p.span = start,start+3*pitch,f"3 × {fmt(pitch)}"
    p.rows = [("Pitch",fmt(pitch)),("Outer width",fmt(outer)),("Inner width",fmt(inner)),
              ("Wrap",fmt(wrap)),("Inner gap",fmt(round(pitch-inner,5))+" REF")]
    return p


def axial(d, order):
    if not {"lead_diameter", "lead_length", "width"} <= d.keys():
        return
    body = d.get("body_length",d.get("length"))
    diameter = d.get("diameter",d["width"])
    wire, tail = d["lead_diameter"], d["lead_length"]
    if order.startswith("CFR-"):
        source = "YAGEO CFR V.3 pp. 2–4"
    elif order.startswith("SQP10"):
        source = "YAGEO SQP/NSP V.4 pp. 2–5"
    else:
        return
    p = Profile("Axial resistor",body+2*tail,diameter,None,source,
                "Straight leads. Board pitch applies after forming.")
    p.plan = "Axial elevation"
    p.rect(tail,0,body,diameter)
    for x in (0,tail+body):
        p.rect(x,(diameter-wire)/2,tail,wire,style="metal")
    p.line(0,diameter/2,p.length,diameter/2,style="axis")
    p.span = tail,tail+body,fmt(body)
    p.labels["length"] = fmt(p.length)+" REF"
    p.labels["width"] = ("Ø" if "diameter" in d else "")+fmt(diameter)
    tol = .5 if order.startswith("CFR-25") else .3 if order.startswith("CFR-12") else 1.5
    p.rows = [("Body length",fmt(body)+" ±"+fmt(tol)),("Wire Ø",fmt(wire)+" ±0.05"),
              ("Straight lead",fmt(tail)+(" ±2" if "diameter" in d else " ±3")),
              ("Body Ø",fmt(diameter)+" ±0.20") if "diameter" in d else ("Body width","9.50 ±1")]
    if d.get("lead_pitch"):
        p.rows.append(("Formed pitch",fmt(d["lead_pitch"])+" REF"))
    return p


def tantalum(d, order):
    if order.startswith("TAJA"):
        source = "KYOCERA AVX TAJ Rev 3 p. 1"
    elif order.startswith("T491B"):
        source = "KEMET T2005_T491 pp. 4, 17"
    else:
        return
    if not {"length","width","height","termination_width"} <= d.keys():
        return
    p = Profile("Polarised tantalum",d["length"],d["width"],d["height"],source,
                "Positive electrode at left. Band denotes anode.")
    w = d["termination_width"]
    t = d.get("termination_length")
    p.plan = "Underside / anode left"
    p.rect(0,0,p.length,p.width)
    y = (p.width-w)/2
    p.rows = [("End width",fmt(w))]
    if t:
        p.rows += [("Length", "3.20 ±0.20"), ("W, H", "1.60 +0.20/-0.10")]
        for x in (0,p.length-t):
            p.rect(x,y,t,w,style="metal")
        p.span = 0,t,fmt(t)
        p.rows.append(("End length",fmt(t)))
    else:
        p.rows = [("End width","2.20 ±0.10"),("L, W, H tol.","±0.20")]
        for x in (0,p.length):
            p.line(x,y,x,y+w,style="body")
        p.note = "Anode left. End lengths unspecified. Body outline."
    if d.get("maximum_height"):
        p.rows.append(("Height max",fmt(d["maximum_height"])))
    return p


def emitter(d, order):
    if {"flange_diameter","lens_diameter","body_height","flange_height"} <= d.keys():
        f, lens = d["flange_diameter"],d["lens_diameter"]
        p = Profile("Round emitter",f,f,d["body_height"],
                    "Everlight DIR-0000930 V5 p. 2" if order=="IR333-A" else "Everlight DIR-0000721 V5 p. 2",
                    "Envelope only. Cathode flat and lens radius omitted.")
        p.circle(f/2,f/2,f/2)
        p.circle(f/2,f/2,lens/2,style="detail")
        p.line(0,f/2,f,f/2,style="axis")
        p.labels["length"] = "Ø"+fmt(f)
        p.span = (f-lens)/2,(f+lens)/2,"Ø"+fmt(lens)
        fh = d["flange_height"]
        p.rect(0,p.height-fh,f,fh,face="side")
        p.rect((f-lens)/2,0,lens,p.height-fh,face="side",style="hidden")
        p.rows = [("Lens Ø",fmt(lens)),("Flange height",fmt(fh))]
        if "lead_pitch" in d:
            p.rows.append(("Lead pitch",fmt(d["lead_pitch"])))
        return p
    if order=="L130-5780001400001":
        p = Profile("LED / optical window",d["body_length"],d["width"],d["height"],
                    "Lumileds DS208 Fig. 2","Moulded body only. Optical centre at package centre.")
        p.rect(0,0,p.length,p.width)
        w,h = d["window_length"],d["window_width"]
        p.rect((p.length-w)/2,(p.width-h)/2,w,h,style="detail")
        p.line(0,p.width/2,p.length,p.width/2,style="axis")
        p.line(p.length/2,0,p.length/2,p.width,style="axis")
        p.rows=[("Window",f"{fmt(w)} × {fmt(h)}"),("Span max",fmt(d["overall_length_max"]))]
        return p


def radial(d, order):
    if {"diameter","body_height","lead_pitch","lead_diameter"} <= d.keys():
        dia = d["diameter"]
        p = Profile("Radial capacitor",dia,dia,d["body_height"],
                    "Nichicon UFG CAT.8100L pp. 1, 3" if order.startswith("UFG") else "Radial / drawing handoff",
                    "Body only. Check taped lead forming separately.")
        p.circle(dia/2,dia/2,dia/2)
        p.labels["length"] = "Ø"+fmt(dia)
        p.plan = "Underside / lead reference"
        for sign in (-1,1):
            p.circle((dia+sign*d["lead_pitch"])/2,dia/2,d["lead_diameter"]/2,style="metal")
        p.span = (dia-d["lead_pitch"])/2,(dia+d["lead_pitch"])/2,fmt(d["lead_pitch"])+" REF"
        p.rows = [(name,fmt(d[key])) for key,name in (("lead_diameter","Lead Ø"),
                  ("body_height_max","Height max"),("diameter_max","Diameter max")) if key in d]
        return p
    if order == "C315C104M5U5TA":
        p = Profile("Radial ceramic capacitor",d["body_length"],d["body_thickness"],d["body_height"],
                    "KEMET C315C104M5U5TA p. 1","Maximum body. Straight leads 7.00 mm minimum.")
        p.labels = {k:fmt(getattr(p,k))+" MAX" for k in ("length","width","height")}
        p.plan = "Underside"
        p.rect(0,0,p.length,p.width)
        for sign in (-1,1):
            p.circle((p.length+sign*d["lead_pitch"])/2,p.width/2,d["lead_diameter"]/2,style="metal")
        p.rows=[("Lead pitch",fmt(d["lead_pitch"])),("Lead Ø",fmt(d["lead_diameter"]))]
        return p


def build(group,part,d):
    order = str(part.get("part_number_manufacturer") or "")
    if group in (1,2):
        rule = series(part)
        if rule:
            return build_chip(part,d,rule)
    if not part.get("drawing_handoff") or not d:
        return
    for maker,pattern,case,values in APPROVALS.get(group, ()):
        if (part.get("manufacturer") == maker and part.get("taxonomy_3") == case
                and re.fullmatch(pattern,order)):
            check(d, **values)
            if group in (2,3):
                return two_end(part,d,order)
            return {4:array,5:axial,10:tantalum,14:emitter,15:radial}[group](d,order)
