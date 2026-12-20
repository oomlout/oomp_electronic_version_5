"""Find KiCad packages, tessellate STEP colour regions and scale display meshes."""

from collections import defaultdict
import os
from pathlib import Path


def locate_model(relative_path, model_root=None):
    from kicad_agents.kicad_cli import installation_directories
    roots = []
    override = model_root or os.environ.get('OOMP_KICAD_3DMODEL_DIR')
    if override:
        roots.append(Path(override))
    else:
        for installation in installation_directories():
            roots.extend([installation / 'share/kicad/3dmodels', installation / 'share/3dmodels'])
        roots.extend([Path('/usr/share/kicad/3dmodels'),
                      Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels')])
    for root in roots:
        path = (root / relative_path).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError('Model path must remain within the selected KiCad model root')
        if path.is_file():
            return path
    raise FileNotFoundError('KiCad package model missing. Set OOMP_KICAD_3DMODEL_DIR or --model-root. No silent geometry fallback.')


def load_coloured_step(path, model):
    """Preserve STEP face colours as explicit material regions, and validate scale."""
    import cadquery as cq
    import numpy as np
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TDocStd import TDocStd_Document
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
    from OCP.TDF import TDF_LabelSequence
    from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
    from OCP.IFSelect import IFSelect_RetDone

    doc = TDocStd_Document(TCollection_ExtendedString('display-model'))
    reader = STEPCAFControl_Reader()
    reader.SetColorMode(True)
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.Transfer(doc):
        raise ValueError(f'Cannot read STEP model: {path}')
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colours = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    labels = TDF_LabelSequence()
    shapes.GetFreeShapes(labels)
    if labels.Length() != 1:
        raise ValueError('This pilot adapter expects one root shape. Assembly transforms need a separate reviewed adapter.')
    shape = cq.Shape.cast(shapes.GetShape_s(labels.Value(1)))
    if not shape.isValid():
        raise ValueError('Invalid KiCad source shape')
    box = shape.BoundingBox()
    lower = np.array([box.xmin, box.ymin, box.zmin])
    upper = np.array([box.xmax, box.ymax, box.zmax])
    actual = upper - lower
    if not np.allclose(actual, model['expected_bounds_mm'], atol=model['dimension_tolerance_mm'], rtol=0):
        raise ValueError(f'Unexpected package dimensions {actual.tolist()}; check units/model selection before rendering')
    groups = defaultdict(lambda: dict(vertices=[], normals=[], triangles=[]))
    colour_counts = defaultdict(int)
    top_marking_faces = 0
    for face in shape.Faces():
        colour = Quantity_Color()
        if not colours.GetColor(face.wrapped, XCAFDoc_ColorType.XCAFDoc_ColorSurf, colour):
            raise ValueError('Source face has no material colour; review this package adapter')
        # OCCT exposes linear RGB internally; STEP's authored palette is sRGB.
        key = ','.join(f'{v:.3f}' for v in colour.Values(Quantity_TOC_sRGB))
        if key not in model['role_by_source_colour']:
            raise ValueError(f'Unreviewed source face colour {key}')
        role = model['role_by_source_colour'][key]
        # The reviewed polarized can has the same STEP colour on its shell and
        # top. Only the flat, metallic upper face receives the ink projection.
        if model.get('metal_top_marking'):
            face_box = face.BoundingBox()
            if (role == 'termination' and face.geomType() == 'PLANE'
                    and abs(face_box.zmin - upper[2]) < .001
                    and abs(face_box.zmax - upper[2]) < .001
                    and face.Area() > 1):
                role = 'coating'
                top_marking_faces += 1
        colour_counts[key] += 1
        vertices, triangles = face.tessellate(0.003, 0.08)
        group = groups[role]
        offset = len(group['vertices'])
        group['vertices'].extend(v.toTuple() for v in vertices)
        group['normals'].extend(face.normalAt(v).toTuple() for v in vertices)
        group['triangles'].extend(tuple(index + offset for index in t) for t in triangles)
    if model.get('metal_top_marking') and top_marking_faces != 1:
        raise ValueError('Expected exactly one reviewed metallic top marking face')
    expected = set(model.get('required_roles', ['coating', 'ceramic', 'termination']))
    supported = {'coating', 'ceramic', 'termination', 'pin_indicator'}
    if not expected or not expected <= supported or set(groups) != expected:
        raise ValueError(f'Material regions {set(groups)} do not match reviewed roles {expected}')
    return groups, lower, upper, dict(colour_counts)


def scale_display_geometry(groups, lower, upper, factors):
    """Scale display-only mesh about its lower bound; transform normals correctly."""
    import numpy as np
    scale = np.asarray(factors, dtype=float)
    if scale.shape != (3,) or not np.all(np.isfinite(scale)) or np.any(scale <= 0):
        raise ValueError('Display scale must contain three finite positive factors')
    lower = np.asarray(lower, dtype=float)
    upper = np.asarray(upper, dtype=float)
    for group in groups.values():
        vertices = np.asarray(group['vertices'], dtype=float)
        normals = np.asarray(group['normals'], dtype=float) / scale
        lengths = np.linalg.norm(normals, axis=1)
        if np.any(~np.isfinite(lengths)) or np.any(lengths <= 0):
            raise ValueError('Cannot transform invalid mesh normals')
        group['vertices'] = (lower + (vertices - lower) * scale).tolist()
        group['normals'] = (normals / lengths[:, None]).tolist()
    return lower, lower + (upper - lower) * scale
