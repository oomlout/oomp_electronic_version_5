import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from kicad_agents import specialized_render_dispatch as dispatch


class SpecialistDispatchTests(unittest.TestCase):
    def test_standard_validation_rejects_unexpected_adapter(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / 'manifest.json').write_text(json.dumps({'model': {'adapter_sha256': 'unexpected'}}))
            with self.assertRaisesRegex(ValueError, 'cannot have a specialist adapter'):
                dispatch.validate_standard_bundle('part', {'model': {}}, folder)

    def test_specialist_validation_still_requires_adapter(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / 'manifest.json').write_text(json.dumps({'model': {}}))
            with self.assertRaisesRegex(ValueError, 'Specialist adapter'):
                dispatch.validate_bundle('part', {'model': {}}, folder)

    def test_74hc4050d_sample_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653'
        builder = dispatch.REGISTRY['display_render_74hc4050d_sample_symbol']
        self.assertEqual(builder(part, Path('staging')), [part, '--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_murata_lqg18hn_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_inductor_0603_39_nano_henry'
        builder = dispatch.REGISTRY['display_render_murata_lqg18hn']
        self.assertEqual(builder(part, Path('staging')), [
            '--part', part, '--recipes', str(dispatch.ROOT / 'source_file/display_render/recipes.json'),
            '--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_ft232rl_logo_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel'
        builder = dispatch.REGISTRY['display_render_ft232rl_logo']
        self.assertEqual(builder(part, Path('staging')), [part, '--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_bme680_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme680'
        builder = dispatch.REGISTRY['display_render_bosch_bme680']
        self.assertEqual(builder(part, Path('staging')), ['--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_bno080_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_ic_sensor_absolute_orientation_lga_28_ceva_bno080'
        builder = dispatch.REGISTRY['display_render_ceva_bno080_marking']
        self.assertEqual(builder(part, Path('staging')), ['--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_bno055_adapter_is_restricted_to_reviewed_part(self):
        part = 'electronic_ic_sensor_absolute_orientation_lga_28_bosch_sensortec_bno055'
        builder = dispatch.REGISTRY['display_render_bosch_bno055_marking']
        self.assertEqual(builder(part, Path('staging')), ['--output', 'staging'])
        with self.assertRaisesRegex(ValueError, 'not been approved'):
            builder('another_part', Path('staging'))

    def test_unregistered_module_is_never_executed(self):
        recipe = {'model': {'required_adapter': {'module': 'display_render_unknown', 'sha256': 'a' * 64}}}
        with patch.object(dispatch.subprocess, 'run') as run:
            with self.assertRaisesRegex(ValueError, 'not been registered'):
                dispatch.dispatch('electronic_example', recipe, 'unused', 'python')
        run.assert_not_called()

    def test_pin_is_required(self):
        with self.assertRaisesRegex(ValueError, 'pin is required'):
            dispatch.dispatch('electronic_example', {'model': {}}, 'unused', 'python')

    def test_changed_source_cannot_be_executed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'kicad_agents').mkdir()
            (root / 'kicad_agents/display_render_known.py').write_text('changed')
            recipe = {'model': {'required_adapter': {'module': 'display_render_known', 'sha256': 'a' * 64}}}
            with patch.object(dispatch, 'ROOT', root), patch.dict(dispatch.REGISTRY, {'display_render_known': lambda *_: []}), patch.object(dispatch.subprocess, 'run') as run:
                with self.assertRaisesRegex(ValueError, 'source has changed'):
                    dispatch.dispatch('electronic_example', recipe, root / 'out', 'python')
            run.assert_not_called()

    def test_install_restores_every_old_artifact_on_failed_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, dest = root / 'source', root / 'dest'
            source.mkdir()
            dest.mkdir()
            for name in dispatch.ARTIFACTS:
                (source / name).write_text('new ' + name)
                (dest / name).write_text('old ' + name)
            (dest / 'unrelated.txt').write_text('keep')
            def validate(folder):
                if folder == dest:
                    raise ValueError('post-install verification failed')
            with self.assertRaisesRegex(ValueError, 'post-install'):
                dispatch.install_bundle(source, dest, validate)
            for name in dispatch.ARTIFACTS:
                self.assertEqual((dest / name).read_text(), 'old ' + name)
            self.assertEqual((dest / 'unrelated.txt').read_text(), 'keep')

    def test_failed_staged_validation_does_not_touch_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            dest = root / 'dest'
            dest.mkdir()
            (dest / 'render.png').write_text('old')
            def reject(_folder):
                raise ValueError('unverified')
            with self.assertRaisesRegex(ValueError, 'unverified'):
                dispatch.install_bundle(root / 'staged', dest, reject)
            self.assertEqual((dest / 'render.png').read_text(), 'old')

    def test_successful_install_keeps_unrelated_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, dest = root / 'source', root / 'dest'
            source.mkdir()
            dest.mkdir()
            for name in dispatch.ARTIFACTS:
                (source / name).write_text('new ' + name)
            (dest / 'unrelated.txt').write_text('keep')
            dispatch.install_bundle(source, dest, lambda _folder: None)
            for name in dispatch.ARTIFACTS:
                self.assertEqual((dest / name).read_text(), 'new ' + name)
            self.assertEqual((dest / 'unrelated.txt').read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
