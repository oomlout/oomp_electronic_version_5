"""Regenerate only the A4 review set. Never modify a catalogue part or standalone SVG."""

from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess

from helper._framework.discovery import ROOT
from helper.dimension.a4 import Sheet
from helper.label.layout import layout, render
from kicad_agents.intake_render import cad_python
from working_drawer_labels import current_part
from . import socket, resistor

HERE = Path(__file__).parent
OUTPUT = HERE / "samples"


def label_page(parts):
    sheet = Sheet()
    sheet.caption(12, 16, "OOMP Electronics")
    sheet.text(12, 29, "Drawer labels", 7.5, bold=True)
    sheet.symbol(269, 11)
    sheet.text(285, 29, "A4  ·  1:1  ·  mm", 4, mono=True, anchor="end")
    sheet.rule(6, 36, 291, 36)
    sheet.rule(6, 55, 291, 55)
    sheet.rule(6, 122, 291, 122)
    sheet.rule(6, 189, 291, 189)
    sheet.rule(98, 36, 98, 189)
    sheet.rule(207, 36, 207, 189)
    sheet.caption(12, 47.5, "Part")
    sheet.caption(114.4, 47.5, "76.2 × 50.8 mm")
    sheet.caption(230, 47.5, "38.1 × 25.4 mm")
    for i, part in enumerate(parts):
        data = layout(part)
        cy = 88.5 + 67*i
        sheet.text(12, cy-6, ("Panel mount DC socket", "0603 chip resistor")[i], 4.6, bold=True)
        sheet.text(12, cy+2, data["bip39"], 3.85, mono=True)
        sheet.text(12, cy+10, data["md5_6_alpha_upper"], 4.4, mono=True, bold=True)
        for size, x, w, h in (("3x2", 114.4, 76.2, 50.8), ("1_5x1", 230, 38.1, 25.4)):
            y = cy-h/2
            svg = render(data, size)
            group = svg[svg.index("<g "):svg.rindex("</g>")+4]
            group = group.replace('id="', f'id="label-{i}-{size}-')
            sheet.elements.append(f'<g transform="translate({x} {y})">{group}</g>')
            sheet.rect(x, y, w, h, 0.18)
    sheet.text(12, 198, "Print at actual size. The fine outlines mark the label edges.", 3.6)
    sheet.text(285, 198, "1 OF 1", 3.6, mono=True, anchor="end")
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 297 210">'
            '<rect width="297" height="210" fill="white"/>' + "\n".join(sheet.elements) +
            '<rect x="6" y="6" width="285" height="198" rx="3" stroke="black" stroke-width="1.058" fill="none"/></svg>')


def export_pdf(sources, destination):
    from pypdf import PdfReader, PdfWriter
    pdf = PdfWriter()
    with TemporaryDirectory() as tmp:
        for i, svg in enumerate(sources):
            page = Path(tmp) / f"{i}.pdf"
            subprocess.run(["inkscape", str(svg), "--export-area-page",
                            "--export-filename=" + str(page)], check=True)
            reader = PdfReader(page)
            assert len(reader.pages) == 1
            box = reader.pages[0].mediabox
            for points, expected in ((box.width, 297), (box.height, 210)):
                if abs(float(points)*25.4/72 - expected) > 0.02:
                    raise ValueError(f"Unexpected page size in {svg}")
            pdf.add_page(reader.pages[0])
        pdf.add_metadata({"/Title": "OOMP Electronics - A4 drawing review"})
        pdf.write(destination)


def main():
    projection = subprocess.run([cad_python(), "-B", "-m", "helper.a4_review.projection"],
                                cwd=ROOT, check=True, text=True, capture_output=True)
    views = json.loads(projection.stdout.splitlines()[-1])
    parts = [current_part(ROOT/"parts"/entry.PART) for entry in (socket, resistor)]
    documents = {"dc_022b": socket.draw(parts[0], views[0]),
                 "resistor_0603": resistor.draw(parts[1], views[1]),
                 "drawer_labels": label_page(parts)}
    OUTPUT.mkdir(exist_ok=True)
    sources = [OUTPUT / "a4_guide.svg"]
    for name, svg in documents.items():
        path = OUTPUT / (name + ".svg")
        path.write_text(svg, encoding="utf-8", newline="\n")
        sources.append(path)
    export_pdf(sources, OUTPUT / "a4_review.pdf")


if __name__ == "__main__":
    main()
