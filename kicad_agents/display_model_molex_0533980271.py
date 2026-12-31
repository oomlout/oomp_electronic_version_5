"""KiCad PicoBlade 53398-0271, Rene Poeschl 2018, CC BY-SA 4.0 with KiCad exception.

Read the locally installed original. Split the fused model by its two STEP
surface colours, keeping the original faces, including the two contacts.
"""
from hashlib import sha256

from helper.three_d.kicad_step.step import locate_model

PART = "electronic_connector_picoblade_1_25_mm_pitch_surface_mount_2_pin_vertical_tin_molex_0533980271"
PACKAGE = "molex_0533980271"
PAGE = 1
STEP = "Connector_Molex.3dshapes/Molex_PicoBlade_53398-0271_1x02-1MP_P1.25mm_Vertical.step"
DIGEST = "7683c156ec655dcf8b49aad13d083340617ef9c1013d5b683880a7f84b8d4cb0"
BOUNDS = [7.65, 4.2, 4.7]
MATERIALS = {"coating": ("plastic", [.80, .755, .61], .39),
             "termination": ("metal", [.72, .71, .66], .34)}


def solids():
    from collections import defaultdict
    import cadquery as cq
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TDocStd import TDocStd_Document
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
    from OCP.TDF import TDF_LabelSequence
    from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
    from OCP.IFSelect import IFSelect_RetDone
    path = locate_model(STEP)
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Recheck PicoBlade materials on the changed STEP")
    doc = TDocStd_Document(TCollection_ExtendedString('picoblade'))
    reader = STEPCAFControl_Reader()
    reader.SetColorMode(True)
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.Transfer(doc):
        raise ValueError('Cannot read PicoBlade STEP')
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colours = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    labels = TDF_LabelSequence()
    shapes.GetFreeShapes(labels)
    if labels.Length() != 1:
        raise ValueError('Unexpected PicoBlade assembly root count')
    shape = cq.Shape.cast(shapes.GetShape_s(labels.Value(1)))
    if not shape.isValid():
        raise ValueError('Invalid PicoBlade model')
    groups = defaultdict(list)
    for face in shape.Faces():
        colour = Quantity_Color()
        found = colours.GetColor(face.wrapped, XCAFDoc_ColorType.XCAFDoc_ColorSurf, colour)
        key = tuple(round(v, 3) for v in colour.Values(Quantity_TOC_sRGB)) if found else None
        groups[key].append(face)

    plastic, tin = (0.894, 0.890, 0.812), (0.824, 0.820, 0.780)
    if {key: len(faces) for key, faces in groups.items()} != {plastic: 66, tin: 60}:
        raise ValueError("Unexpected PicoBlade colour groups")
    yield "coating", cq.Compound.makeCompound(groups[plastic])
    yield "termination", cq.Compound.makeCompound(groups[tin])
