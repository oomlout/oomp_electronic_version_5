"""Tessellate an existing STEP model for the intake display render."""
import json
import sys
from collections import defaultdict
import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
from OCP.TDF import TDF_LabelSequence
from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
from OCP.IFSelect import IFSelect_RetDone

def convert(source, output):
    doc = TDocStd_Document(TCollection_ExtendedString('intake-display'))
    reader = STEPCAFControl_Reader()
    reader.SetColorMode(True)
    if reader.ReadFile(source) != IFSelect_RetDone or not reader.Transfer(doc):
        raise ValueError('Could not read STEP model')
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colours = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    labels = TDF_LabelSequence()
    shapes.GetFreeShapes(labels)
    if labels.Length() < 1:
        raise ValueError('STEP model has no geometry')
    groups = defaultdict(lambda: {'vertices': [], 'triangles': []})
    for i in range(1, labels.Length() + 1):
        shape = cq.Shape.cast(shapes.GetShape_s(labels.Value(i)))
        if not shape.isValid():
            raise ValueError('Invalid STEP geometry')
        for face in shape.Faces():
            color = Quantity_Color()
            if colours.GetColor(face.wrapped, XCAFDoc_ColorType.XCAFDoc_ColorSurf, color):
                rgb = tuple(round(float(x), 3) for x in color.Values(Quantity_TOC_sRGB))
            else:
                rgb = (0.32, 0.34, 0.37)
            group = groups[rgb]
            vertices, triangles = face.tessellate(0.015, 0.10)
            offset = len(group['vertices'])
            group['vertices'].extend([list(v.toTuple()) for v in vertices])
            group['triangles'].extend([[offset + x for x in t] for t in triangles])
    if not groups or not any(g['triangles'] for g in groups.values()):
        raise ValueError('No mesh faces found in STEP model')
    with open(output, 'w', encoding='utf-8') as f:
        json.dump([{'color': k, **v} for k, v in groups.items()], f)

if __name__ == '__main__':
    convert(sys.argv[1], sys.argv[2])
