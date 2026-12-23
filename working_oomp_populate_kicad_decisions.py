"""Exact CAD exceptions. The live review queue is never a build input."""

import csv
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from oomp_populate_helper import build_oomp_id


KINDS = ('symbol', 'machine_solder', 'hand_solder')
HOLE_LIBRARY = 'OOMP_MountingHole'


@lru_cache(maxsize=1)
def decisions():
    result = {}
    path = Path(__file__).with_name('config') / 'kicad_review_decisions.csv'
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            key, mode = row['id'], row['decision']
            if not key or key in result or mode not in (
                    'recheck', 'partial_approved', 'mounting_hole', 'not_applicable', 'cad_optional'):
                raise ValueError(f'Invalid or duplicate CAD decision for {key}')
            if mode == 'partial_approved':
                if not (row['symbol'] or row['machine_solder']) or not row['asset_digest']:
                    raise ValueError(f'Expected an approved CAD subset for {key}')
                if row['hand_solder'] and not row['machine_solder']:
                    raise ValueError(f'Hand footprint requires an approved machine footprint for {key}')
                if row['symbol'] and row['machine_solder'] and not row['reason'].strip():
                    raise ValueError(f'Independent CAD approvals require a compatibility blocker for {key}')
            elif any(row[k] for k in KINDS):
                raise ValueError(f'Unexpected partial selections for {key}')
            if mode in ('not_applicable', 'cad_optional') and not row['reason'].strip():
                raise ValueError(f'Missing CAD exemption reason for {key}')
            if mode == 'cad_optional' and not key.startswith('electronic_heatsink_'):
                raise ValueError(f'Optional mechanical CAD is restricted to heatsinks: {key}')
            result[key] = row
    return result


def decision_for(part):
    # Use the taxonomy in both population and rebuilds. Never trust an ID
    # copied into the metadata of a different part.
    return decisions().get(build_oomp_id(part.copy()), {})


def partial_matches(row, assets):
    if row.get('decision') != 'partial_approved':
        return False
    signature = sorted((a['kind'], a['source'], a['source_sha256'], a['sha256']) for a in assets)
    return hashlib.sha256(json.dumps(signature).encode()).hexdigest() == row['asset_digest']


def hole_name(key):
    return key.removeprefix('mechanical_mounting_hole_')


def apply_decision(part):
    row = decision_for(part)
    if not row:
        return
    mode = row['decision']
    selection = part['kicad']
    selection['allow_project_fallback'] = False
    if mode == 'recheck':
        # The selections are leads only. select_sources holds publication
        # until review replaces this row with an exact master registration.
        return
    if mode in ('not_applicable', 'cad_optional'):
        if any(selection.get(k) for k in KINDS):
            raise ValueError(f"{row['id']} is exempt from CAD but selects a PCB master")
        part['pcb_mountable'] = mode == 'cad_optional'
        selection.update(applicability='not_applicable', reason=row['reason'])
    elif mode == 'partial_approved':
        selection.update({k: row[k] for k in KINDS})
    elif mode == 'mounting_hole':
        key = row['id']
        size = part['hole_size_mm']
        x, y = size['x'], size['y']
        shape, plating = part['hole_style'], part['hole_plating']
        token = f'{x:g}_mm' + (f'_x_{y:g}_mm' if shape == 'slot' else '')
        if (f"mechanical_mounting_hole_{token.replace('.', '_')}_{shape}_{plating}" != key
                or (shape == 'round' and (x != y or part['hole_diameter_mm'] != x))):
            raise ValueError(f'{key} dimensions disagree with taxonomy')
        name = HOLE_LIBRARY + ':' + hole_name(key)
        symbol = 'Mechanical:MountingHole' + ('_Pad' if plating == 'plated' else '')
        selection.update(symbol=symbol, machine_solder=name, hand_solder=name)
