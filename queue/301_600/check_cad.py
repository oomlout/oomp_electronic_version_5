"""Check only the selected catalogue records. Optionally install missing custom land masters."""
import argparse
import json
from pathlib import Path
import sys

from check_scenes import HERE, ROOT, catalogue_record, REUSED

import zcode_part_details as definitions
import yaml
from kicad_agents import cad_custom
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_library_agent import Masters


def check(ranks, install=False, orders=None, recipes=None):
    masters = Masters()
    if orders is None:
        orders = json.loads((HERE / 'orders.json').read_bytes())
    if recipes is None:
        recipes = json.loads((ROOT / 'source_file/display_render/recipes.json').read_bytes())
    for rank in ranks or orders:
        for suffix, (order, _, _) in orders[str(rank)].items():
            key, = [k for k, r in recipes.items() if r.get('represented_mpn') == order]
            ref = str(rank) + suffix
            path = ROOT / catalogue_record(ref, key)
            part = yaml.safe_load(path.read_bytes()) if ref in REUSED else definitions.read_definition(path)
            sel = part['kicad']
            fp = sel['machine_solder']
            if fp.startswith('OOMP_Custom:'):
                target = ROOT / 'source_file/kicad_library/OOMP_Custom.pretty' / (key + '.kicad_mod')
                if install and not target.exists():
                    target.parent.mkdir(exist_ok=True)
                    content = sx.document(cad_custom.footprint(cad_custom.recipe(key)))
                    with target.open('xb') as stream:
                        stream.write(content.encode())
                cad_custom.footprint_path(key)
            cad_custom.check(key, sel, masters)
            sym = masters.symbol(sel['symbol'])
            if part.get('kicad_symbol_variant') == 'nexperia_74hc4066bq_optional_exposed_land':
                from copy import deepcopy
                from kicad_agents.kicad_library_agent import add_nexperia_4066_exposed_land
                sym = deepcopy(sym)
                add_nexperia_4066_exposed_land(sym)
            pins = {sx.value(pin, 'number') for unit in sx.children(sym, 'symbol')
                    for pin in sx.children(unit, 'pin')}
            if fp:
                doc = sx.parse(masters.footprint_path(fp).read_text(encoding='utf8'))
                pads = {str(pad[1]) for pad in sx.children(doc, 'pad') if pad[1]}
                if ref in {'489', '1097'}:
                    tabs = [pad for pad in sx.children(doc, 'pad') if pad[1] == "MP"]
                    if len(tabs) != 2 or pins != set('123456'):
                        raise ValueError('Check top-entry JST SH mounting tabs')
                    pads.remove('MP')
                if pads != pins:
                    raise ValueError(f'{key} check pins {pins ^ pads}')
            print(rank, order, 'CAD checked' if fp else 'symbol only')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--install-missing', action='store_true')
    parser.add_argument('ranks', nargs='*', type=int)
    args = parser.parse_args()
    check(args.ranks, args.install_missing)
