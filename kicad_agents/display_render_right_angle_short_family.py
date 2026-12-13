"""Evidence-checked generic right-angle headers with short board tails."""
import copy, hashlib, json, math, os, tempfile
from pathlib import Path
import yaml
from kicad_agents.display_render import ROOT, RECIPES
from kicad_agents.display_render_generic_led_0201_queue import PART as PILOT

HASHES = {
    1:'9c032e99f2f5c73475de8b08171a988142b5b048207320f8133d9145a3243c3b',
    5:'f25d9c44eb5290ddc494dd60f0ffa8c433b9d2e0745f0240d54d2c15a6fe0521',
    20:'a611b031937589125e3264d4a63f9c35d88964525f26bfff829ece78e82d0d6f',
    40:'c6131088b2124f67091cbee4adf2aa4e3b9f1be1c2ae8710d072033515a71e5f',
}
EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_RIGHT_ANGLE_SHORT_FAMILY_RESEARCH.md')
ALL_EVIDENCE = Path('kicad_agents/component_records/DISPLAY_RENDER_RIGHT_ANGLE_SHORT_ALL_MODELS.md')
AUDIT = ROOT / 'source_file/display_render/right_angle_short_model_audit.json'
if hashlib.sha256(AUDIT.read_bytes()).hexdigest() != '67a259f51f2e8899d7e4e00e21a60b62a4265faab4c2d2c5cb7929a2b628d109':
    raise ValueError('Reviewed model audit changed')
audit = json.loads(AUDIT.read_bytes())
for key, value in audit.items():
    n = int(key)
    if n in HASHES and HASHES[n] != value['sha256']: raise ValueError('Inspected model hash differs')
    HASHES[n] = value['sha256']

def part_id(n):
    if n not in HASHES: raise ValueError('Size has not yet been individually inspected')
    return f'electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_short_pin_{n}_pin'

def prepare_for(n, recipes):
    part = part_id(n)
    record = yaml.safe_load((ROOT/'parts_source'/part/'working.yaml').read_bytes())
    dims = record['dimensions_mm']; header = record['header_dimensions_mm']
    expected_footprint = f'Connector_PinHeader_2.54mm:PinHeader_1x{n:02d}_P2.54mm_Horizontal'
    if ((record.get('kicad') or {}).get('machine_solder') != expected_footprint
        or not math.isclose(dims['length'],2.54,abs_tol=.001)
        or not math.isclose(dims['width'],2.54*n,abs_tol=.001)
        or any(not math.isclose(header[k],v,abs_tol=.001) for k,v in {'pin_pitch':2.54,'pin_length_tail':3.,'pin_length_post':6.,'pin_square':.64}.items())):
        raise ValueError('Source dimensions or footprint changed')
    model = f'Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x{n:02d}_P2.54mm_Horizontal.step'
    recipe = copy.deepcopy(recipes[PILOT])
    recipe.update(family='connector',package=f'right_angle_short_tail_2_54_{n}p',represented_manufacturer='Unspecified',represented_mpn=f'generic 1x{n} header')
    recipe['disable_bump_for'] = ['coating','termination']
    recipe['model'].update(relative_path=model,source_url='https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/'+model,
        copyright='2017 kicad StepUp',sha256=HASHES[n],expected_bounds_mm=[10.36,round(2.54*n,2),5.54],dimension_tolerance_mm=.015,
        required_roles=['coating','termination'],role_by_source_colour={'0.148,0.145,0.145':'coating','0.859,0.738,0.496':'termination'})
    evidence = EVIDENCE if n in (1,5,20,40) else ALL_EVIDENCE
    recipe['marking'] = {'policy':'unmarked_illustration','text':'','font_file':'arialbd.ttf',
        'evidence':{'file':evidence.as_posix(),'sha256':hashlib.sha256((ROOT/evidence).read_bytes()).hexdigest(),
            'document':'Generic short-tail header family reference and KiCad model inspection','source_record':f'parts_source/{part}/working.yaml'},
        'appearance_status':'Unmarked generic illustration; production markings are unknown.'}
    recipe['appearance_status'] = (f'Generic {n}-position right-angle header, 3 mm board tails and 6 mm mating posts. '
        'Black housing and silver-coloured contacts are illustrative; exact manufacturer and finish are unspecified. Display only.')
    return recipe

def stage_many(positions):
    original=RECIPES.read_bytes(); recipes=json.loads(original)
    for n in positions:
        part=part_id(n); recipe=prepare_for(n,recipes)
        if part in recipes and recipes[part]!=recipe: raise ValueError('Preserving different existing recipe')
        recipes[part]=recipe
    with tempfile.NamedTemporaryFile(dir=RECIPES.parent,delete=False) as f:
        temp=Path(f.name); f.write((json.dumps(recipes,ensure_ascii=False,indent=2)+'\n').encode()); f.flush(); os.fsync(f.fileno())
    try:
        if RECIPES.read_bytes()!=original: raise RuntimeError('Recipes changed')
        os.replace(temp,RECIPES)
    finally:
        if temp.exists(): temp.unlink()

def stage(n):
    stage_many([n])
