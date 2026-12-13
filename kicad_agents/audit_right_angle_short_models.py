"""Individually inspect all generic short-tail right-angle KiCad STEP models."""
import json, math
from pathlib import Path
import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
from OCP.TDF import TDF_LabelSequence
from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
from kicad_agents.display_render import locate_model, digest

results = {}
for n in range(1,41):
    path=locate_model(f'Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x{n:02d}_P2.54mm_Horizontal.step')
    doc=TDocStd_Document(TCollection_ExtendedString('header inspection'))
    reader=STEPCAFControl_Reader(); reader.SetColorMode(True)
    if int(reader.ReadFile(str(path))) != 1 or not reader.Transfer(doc): raise ValueError(f'Cannot read {n}')
    shape_tool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); colors=XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    labels=TDF_LabelSequence(); shape_tool.GetFreeShapes(labels)
    if labels.Length()!=1: raise ValueError(f'Unexpected roots {n}')
    shape=cq.Shape.cast(shape_tool.GetShape_s(labels.Value(1)))
    if not shape.isValid(): raise ValueError(f'Invalid geometry {n}')
    box=shape.BoundingBox(); dims=[box.xlen,box.ylen,box.zlen]
    if any(not math.isclose(a,b,abs_tol=.015) for a,b in zip(dims,[10.36,2.54*n,5.54])): raise ValueError((n,dims))
    counts={}
    for face in shape.Faces():
        color=Quantity_Color()
        if not colors.GetColor(face.wrapped,XCAFDoc_ColorType.XCAFDoc_ColorSurf,color): raise ValueError(f'Missing colour {n}')
        key=','.join(f'{x:.3f}' for x in color.Values(Quantity_TOC_sRGB)); counts[key]=counts.get(key,0)+1
    if counts!={'0.148,0.145,0.145':6*n+4,'0.859,0.738,0.496':21*n}: raise ValueError((n,counts))
    results[n]={'sha256':digest(path),'bounds_mm':dims,'face_colours':counts}
    print('Checked',n,flush=True)
Path('tmp/display_render/terra_backfill/right_angle_short_model_audit.json').write_text(json.dumps(results,indent=2)+'\n')
