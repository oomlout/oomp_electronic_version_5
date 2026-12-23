from pathlib import Path
import pytest
from kicad_agents import kicad_sexpr as sx
import working_oomp_populate_kicad_reviewed as reviewed

ROOT = Path(__file__).resolve().parents[2]
IDS = {
 'ti':'electronic_ic_power_management_buck_converter_vssop_10_texas_instruments_tps62000dgsr',
 'adxl':'electronic_sensor_accelerometer_lga_14_analog_devices_adxl345',
 'bmp':'electronic_sensor_pressure_temperature_lga_10_bosch_bmp388',
 'l86':'electronic_sensor_gnss_module_quectel_l86_m33',
 'jst':'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb',
}
def pads(key):
 p=ROOT/'parts'/key/'data/kicad/machine_solder'/f'{key}.kicad_mod'
 return sx.children(sx.parse(p.read_text(encoding='utf8')), 'pad')
def xy(p, field):
 return tuple(float(x) for x in sx.child(p,field)[1:3])

def test_l86_fig27_oval_land_centres_and_pin_one():
 p={int(p[1]):p for p in pads(IDS['l86'])}
 assert set(p)==set(range(1,13))
 assert xy(p[1],'at')==(7.75,5.85) and xy(p[7],'at')==(-7.75,-6.85)
 assert all(x[3]=='oval' and xy(x,'size')==(2.5,1.0) for x in p.values())
 assert all(set(sx.child(x,'layers')[1:])=={'F.Cu','F.Mask','F.Paste'} for x in p.values())

def test_jst_all_contacts_and_soldered_anchors():
 pp=pads(IDS['jst']); numbered=[p for p in pp if p[1]]; anchors=[p for p in pp if not p[1]]
 assert [int(p[1]) for p in numbered]==list(range(1,17))
 assert [xy(p,'at') for p in numbered]==[(i-7.5,3.425) for i in range(16)]
 assert all(xy(p,'size')==(.6,1.55) for p in numbered)
 assert [xy(p,'at') for p in anchors]==[(-8.8,.9),(8.8,.9)]
 assert all(xy(p,'size')==(1.2,1.8) and set(sx.child(p,'layers')[1:])=={'F.Cu','F.Mask','F.Paste'} for p in anchors)

def test_bottom_view_bmp_is_mirrored_once():
 p={int(p[1]):p for p in pads(IDS['bmp'])}
 assert xy(p[1],'at')==(.25,-.7625) and xy(p[3],'at')==(-.7625,-.5)
 assert xy(p[10],'at')==(.7625,-.5) and set(p)==set(range(1,11))

def test_ti_rounded_lands_and_mask():
 pp=pads(IDS['ti']); assert len(pp)==10
 assert all(p[3]=='roundrect' and xy(p,'size')==(1.45,.3) for p in pp)
 assert all(float(sx.child(p,'solder_mask_margin')[1])==.05 for p in pp)

def test_exact_guards_reject_changed_selection_and_do_not_promote_near_misses(monkeypatch):
 for alias,flag in [('ti','kicad_ti_power_review_verified'),('l86','kicad_gnss_review_verified'),('jst','kicad_jst_bm16b_review_verified')]:
  key=IDS[alias]; row=dict(reviewed.reviewed_masters()[key]); monkeypatch.setattr(reviewed,'reviewed_masters',lambda row=row,key=key:{key:row})
  extras={key:{}}; reviewed.apply_reviewed_masters(extras); assert extras[key][flag] is True and extras[key]['kicad']['allow_project_fallback'] is False
  near={key+'_other':{}}; reviewed.apply_reviewed_masters(near); assert flag not in near[key+'_other']
  row['machine_solder']='Wrong:Master'
  with pytest.raises(ValueError): reviewed.apply_reviewed_masters({key:{}})
  monkeypatch.undo()
