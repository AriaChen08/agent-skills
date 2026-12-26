import importlib.util
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/whole-person-companion/scripts/health_log.py'
spec = importlib.util.spec_from_file_location('health_log', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'private/health.sqlite3'
        self.log = module.Journal(self.path)
        self.record = {'source': 'synthetic-test', 'timezone': 'Asia/Shanghai', 'sleep_hours': 7.5}

    def test_opt_in_required_without_creating_files(self):
        self.assertFalse(self.log.status()['consent'])
        self.assertEqual(self.log.rows('2026-12-01', '2026-12-07'), [])
        with self.assertRaises(ValueError):
            self.log.put('2026-12-01', self.record)
        self.assertFalse(self.path.parent.exists())

    def test_revoke_retains_records_blocks_writes(self):
        self.log.consent(True)
        self.log.put('2026-12-01', self.record)
        self.log.consent(False)
        with self.assertRaises(ValueError):
            self.log.put('2026-12-02', self.record)
        self.assertEqual(len(self.log.rows('2026-12-01', '2026-12-07')), 1)
        self.assertEqual(self.log.delete('2026-12-01')['deleted_records'], 1)

    def test_replacement_and_missing_values(self):
        self.log.consent(True)
        self.log.put('2026-12-01', self.record)
        self.log.put('2026-12-01', dict(self.record, sleep_hours=8))
        self.log.put('2026-12-03', {'source': 'synthetic-test', 'timezone': 'Asia/Shanghai', 'exercise_minutes': 0})
        summary = self.log.summary('2026-12-01', '2026-12-07')
        self.assertEqual(summary['recorded_days'], 2)
        self.assertEqual(summary['window_days'], 7)
        self.assertEqual(summary['metrics']['sleep_hours'], {'n': 1, 'mean': 8})
        self.assertEqual(summary['metrics']['exercise_minutes'], {'n': 1, 'mean': 0})
        self.assertEqual(summary['metrics']['steps'], {'n': 0, 'mean': None})

    def test_validation_rejects_invalid_data(self):
        for field, value in [('sleep_hours', 25), ('sleep_hours', float('nan')),
                             ('steps', True), ('steps', 2.5), ('weight_kg', 0),
                             ('mood', 0), ('mood', 5.5), ('source', ''),
                             ('timezone', 'Not/AZone'), ('observed_at', '2026-12-01'),
                             ('nutrition_note', None), ('secret', 'unrequested')]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                module.validate(dict(self.record, **{field: value}))
        for day in ('2026-02-30', '20261201', 'yesterday'):
            with self.assertRaises(ValueError):
                module.iso_day(day)

    def test_invalid_query_ranges(self):
        for start, end in [('2026-12-07', '2026-12-01'), ('2025-01-01', '2026-12-01')]:
            with self.assertRaises(ValueError):
                self.log.rows(start, end)

    def test_delete_and_purge_remove_data_and_consent(self):
        self.log.consent(True)
        self.log.put('2026-12-01', self.record)
        self.assertEqual(self.log.delete('2026-12-01')['deleted_records'], 1)
        self.assertEqual(self.log.rows('2026-12-01', '2026-12-01'), [])
        self.log.put('2026-12-02', self.record)
        self.log.purge()
        self.assertFalse(self.path.exists())
        self.assertFalse(self.log.status()['consent'])
        with self.assertRaises(ValueError):
            self.log.put('2026-12-02', self.record)

    @unittest.skipUnless(sys.platform != 'win32', 'POSIX permissions')
    def test_private_permissions(self):
        self.log.consent(True)
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(self.path.parent.stat().st_mode), 0o700)

    def test_cli_round_trip_and_redacted_errors(self):
        def run(*args, payload=None):
            return subprocess.run([sys.executable, str(SCRIPT), '--store', str(self.path), *args],
                                  input=payload, text=True, capture_output=True)
        self.assertEqual(run('consent', 'on').returncode, 0)
        saved = run('put', '--date', '2026-12-01', payload=json.dumps(self.record))
        self.assertEqual(saved.returncode, 0, saved.stderr)
        rows = run('list', '--start', '2026-12-01', '--end', '2026-12-01')
        self.assertEqual(json.loads(rows.stdout)[0]['data'], self.record)
        invalid = run('put', '--date', '2026-12-01', payload='sensitive-synthetic-marker')
        self.assertEqual(invalid.returncode, 2)
        self.assertNotIn('sensitive-synthetic-marker', invalid.stderr)
        self.assertEqual(run('purge').returncode, 0)

    def test_symlink_store_rejected(self):
        self.path.parent.mkdir()
        target = self.path.parent / 'other'
        target.write_text('unrelated')
        self.path.symlink_to(target)
        with self.assertRaises(ValueError):
            self.log.purge()
        self.assertEqual(target.read_text(), 'unrelated')

    def test_meals_workouts_and_watch_fields_round_trip(self):
        self.log.consent(True)
        record = dict(self.record,
                      resting_heart_rate_bpm=60, hrv_sdnn_ms=45,
                      wrist_temperature_deviation_c=-0.3,
                      oxygen_saturation_percent=98,
                      field_sources={'hrv_sdnn_ms': 'synthetic-watch'},
                      meals=[{'description': '合成早餐记录', 'source': 'synthetic-test',
                              'estimated': True, 'protein_g': 20,
                              'time': '2026-12-01T08:00:00+08:00'}],
                      workouts=[{'type': 'synthetic-walk', 'source': 'synthetic-watch',
                                 'duration_minutes': 30, 'distance_km': 2}])
        self.log.put('2026-12-01', record)
        self.assertEqual(self.log.rows('2026-12-01', '2026-12-01')[0]['data'], record)
        summary = self.log.summary('2026-12-01', '2026-12-07')
        self.assertEqual(summary['meal_entries'], 1)
        self.assertEqual(summary['workout_entries'], 1)
        self.assertEqual(summary['field_sources']['hrv_sdnn_ms'], ['synthetic-watch'])
        self.assertEqual(summary['metrics']['hrv_sdnn_ms'], {'n': 1, 'mean': 45})

    def test_reject_invalid_events_and_sources(self):
        cases = [
            {'meals': []},
            {'meals': [{'description': 'synthetic', 'source': 'test', 'estimated': 'yes'}]},
            {'meals': [{'description': 'synthetic', 'source': 'test', 'estimated': True, 'protein_g': -1}]},
            {'workouts': [{'type': 'walk', 'source': 'test', 'duration_minutes': True}]},
            {'workouts': [{'type': 'walk', 'source': 'test', 'duration_minutes': 30, 'time': '08:00'}]},
            {'oxygen_saturation_percent': 101},
            {'hrv_sdnn_ms': float('inf')},
            {'field_sources': {'hrv_sdnn_ms': 'test'}},
        ]
        for extra in cases:
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                module.validate(dict(self.record, **extra))


if __name__ == '__main__':
    unittest.main()
