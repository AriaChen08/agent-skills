"""Run with python3 -B -m unittest discover -s tests -v. All data is synthetic."""
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import threading
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/emotional-companion/scripts/memory.py'


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='companion-test-')
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name) / 'private'

    def command(self, *args):
        return [sys.executable, '-B', str(SCRIPT), '--directory', str(self.directory), *args]

    def invoke(self, request=None, confirmed=True, success=True):
        args = ['show'] if request is None else ['apply'] + (['--confirmed'] if confirmed else [])
        result = subprocess.run(self.command(*args), input=json.dumps(request) if request is not None else None,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return json.loads(result.stdout if success else result.stderr)

    def add(self, revision=0, content='先听后分析'):
        return self.invoke({'op': 'add', 'expected_revision': revision, 'kind': 'preference',
                            'content': content, 'basis': '用户明确确认'})

    def test_empty_read_creates_no_data(self):
        self.assertEqual(self.invoke()['records'], [])
        self.assertFalse(self.directory.exists())

    def test_confirmation_required(self):
        self.invoke({'op': 'clear', 'expected_revision': 0}, confirmed=False, success=False)
        self.assertFalse(self.directory.exists())

    def test_round_trip_and_permissions(self):
        added = self.add()
        data = self.invoke()
        self.assertEqual(data['records'][0]['content'], '先听后分析')
        self.assertEqual(added['id'], data['records'][0]['id'])
        self.assertEqual(data['revision'], 1)
        self.assertEqual(stat.S_IMODE(self.directory.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((self.directory / 'memory.json').stat().st_mode), 0o600)

    def test_replace_keeps_id_and_removes_old_text(self):
        record_id = self.add()['id']
        self.invoke({'op': 'replace', 'expected_revision': 1, 'id': record_id,
                     'kind': 'preference', 'content': '直接但温和', 'basis': '用户更正偏好'})
        data = self.invoke()
        self.assertEqual(data['records'][0]['id'], record_id)
        self.assertEqual(data['records'][0]['content'], '直接但温和')
        self.assertNotIn('先听后分析', (self.directory / 'memory.json').read_text())
        self.assertEqual(set(p.name for p in self.directory.iterdir()), {'memory.json', '.lock'})

    def test_delete_only_selected_record(self):
        first = self.add()['id']
        self.add(1, '不要强制打分')
        self.invoke({'op': 'delete', 'expected_revision': 2, 'id': first})
        data = self.invoke()
        self.assertEqual(len(data['records']), 1)
        self.assertEqual(data['records'][0]['content'], '不要强制打分')
        self.assertNotIn('先听后分析', (self.directory / 'memory.json').read_text())

    def test_clear_does_not_retain_private_content(self):
        self.add()
        self.invoke({'op': 'clear', 'expected_revision': 1})
        self.assertEqual(self.invoke(), {'schema': 1, 'revision': 2, 'records': []})

    def test_stale_write_preserves_current_data(self):
        self.add()
        before = (self.directory / 'memory.json').read_bytes()
        self.invoke({'op': 'clear', 'expected_revision': 0}, success=False)
        self.assertEqual((self.directory / 'memory.json').read_bytes(), before)

    def test_unknown_id_cannot_delete_others(self):
        self.add()
        self.invoke({'op': 'delete', 'expected_revision': 1, 'id': 'absent'}, success=False)
        self.assertEqual(len(self.invoke()['records']), 1)

    def test_damaged_json_is_not_overwritten_or_echoed(self):
        self.directory.mkdir()
        path = self.directory / 'memory.json'
        path.write_text('{SECRET_INVALID')
        result = self.invoke({'op': 'clear', 'expected_revision': 0}, success=False)
        self.assertNotIn('SECRET_INVALID', json.dumps(result))
        self.assertEqual(path.read_text(), '{SECRET_INVALID')

    def test_invalid_schema_or_request_is_rejected(self):
        for req in ({'op': 'clear', 'expected_revision': True},
                    {'op': 'clear', 'expected_revision': 0, 'content': 'extra'},
                    {'op': 'add', 'expected_revision': 0, 'kind': 'diagnosis', 'content': 'x', 'basis': 'x'}):
            self.invoke(req, success=False)
        self.assertFalse((self.directory / 'memory.json').exists())
        self.directory.mkdir(exist_ok=True)
        path = self.directory / 'memory.json'
        invalid = {'schema': 1, 'revision': 1, 'records': [{'kind': 'context'}]}
        path.write_text(json.dumps(invalid))
        self.invoke(success=False)
        self.assertEqual(json.loads(path.read_text()), invalid)

    def test_symlink_is_rejected(self):
        self.directory.mkdir()
        outside = Path(self.temp.name) / 'outside'
        outside.write_text('untouched')
        (self.directory / 'memory.json').symlink_to(outside)
        self.invoke({'op': 'clear', 'expected_revision': 0}, success=False)
        self.assertEqual(outside.read_text(), 'untouched')

    def test_concurrent_writes_allow_only_one_same_revision(self):
        request = json.dumps({'op': 'add', 'expected_revision': 0, 'kind': 'preference',
                              'content': 'synthetic', 'basis': 'test'})
        procs = [subprocess.Popen(self.command('apply', '--confirmed'), stdin=subprocess.PIPE,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for _ in range(2)]
        start = threading.Barrier(2)

        def submit(proc):
            start.wait(timeout=10)
            return proc.communicate(request, timeout=10)

        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(submit, procs))
        self.assertEqual(sorted(p.returncode for p in procs), [0, 1])
        self.assertEqual(len(self.invoke()['records']), 1)


if __name__ == '__main__':
    unittest.main()
