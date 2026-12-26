#!/usr/bin/env python3
"""Private local, revision-checked memory. Mutations accept JSON through stdin."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import uuid

KINDS = {'preference', 'context', 'pattern', 'strength', 'helpful'}
DEFAULT_DIRECTORY = Path.home() / '.local/share/emotional-companion'


def text(value, label):
    if not isinstance(value, str) or not value.strip() or len(value) > 2000:
        raise ValueError(label + ' must contain 1–2000 characters')
    return value.strip()


def read(directory):
    path = directory / 'memory.json'
    if directory.is_symlink() or path.is_symlink():
        raise ValueError('Symlinked memory locations are not supported')
    if not path.exists():
        return {'schema': 1, 'revision': 0, 'records': []}
    if not path.is_file():
        raise ValueError('Memory must be a regular file')
    data = json.loads(path.read_text(encoding='utf-8'))
    if (not isinstance(data, dict) or data.get('schema') != 1
            or type(data.get('revision')) is not int or data['revision'] < 0
            or not isinstance(data.get('records'), list)):
        raise ValueError('Unsupported or damaged memory; no changes made')
    ids = set()
    for item in data['records']:
        if not isinstance(item, dict) or item.get('kind') not in KINDS:
            raise ValueError('Invalid memory record; no changes made')
        for field in ('id', 'content', 'basis', 'created_at', 'updated_at'):
            text(item.get(field), field)
        if item['id'] in ids:
            raise ValueError('Duplicate record ID; no changes made')
        ids.add(item['id'])
    return data


@contextmanager
def locked(directory):
    if directory.is_symlink():
        raise ValueError('Symlinked memory locations are not supported')
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory.chmod(0o700)
    fd = os.open(directory / '.lock', os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError('Lock must be a regular file')
        os.fchmod(fd, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def write(directory, data):
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=directory,
                                         prefix='.memory-', delete=False) as stream:
            temp = Path(stream.name)
            os.fchmod(stream.fileno(), 0o600)
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, directory / 'memory.json')
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def apply(directory, request):
    if not isinstance(request, dict):
        raise ValueError('Request must be a JSON object')
    op = request.get('op')
    required = {'op', 'expected_revision'}
    if op == 'add':
        required |= {'kind', 'content', 'basis'}
    elif op == 'replace':
        required |= {'id', 'kind', 'content', 'basis'}
    elif op == 'delete':
        required |= {'id'}
    elif op != 'clear':
        raise ValueError('Unsupported operation')
    if set(request) != required:
        raise ValueError('Unexpected or missing request fields')
    if type(request['expected_revision']) is not int or request['expected_revision'] < 0:
        raise ValueError('expected_revision must be a nonnegative integer')
    if op in {'add', 'replace'}:
        if request['kind'] not in KINDS:
            raise ValueError('Unsupported kind')
        text(request['content'], 'content')
        text(request['basis'], 'basis')
    if op in {'replace', 'delete'}:
        text(request['id'], 'id')
    with locked(directory):
        data = read(directory)
        if request['expected_revision'] != data['revision']:
            raise ValueError('Revision conflict; reread and reconfirm if content changed')
        records = data['records']
        now = datetime.now(timezone.utc).isoformat(timespec='seconds')
        result_id = None
        if op in {'replace', 'delete'}:
            item = next((x for x in records if x['id'] == request['id']), None)
            if item is None:
                raise ValueError('Record not found; no changes made')
            result_id = item['id']
            if op == 'delete':
                records.remove(item)
        if op in {'add', 'replace'}:
            if op == 'add':
                item = {'id': uuid.uuid4().hex, 'created_at': now}
                records.append(item)
            item.update(kind=request['kind'], content=request['content'].strip(),
                        basis=request['basis'].strip(), updated_at=now)
            result_id = item['id']
        if op == 'clear':
            data['records'] = []
        data['revision'] += 1
        write(directory, data)
        return {'ok': True, 'operation': op, 'revision': data['revision'],
                'id': result_id, 'count': len(data['records'])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, default=DEFAULT_DIRECTORY,
                        help='Dedicated private data directory; do not use the skill/project directory')
    parser.add_argument('command', choices=('show', 'apply'))
    parser.add_argument('--confirmed', action='store_true', help='Agent has explicit user consent for this exact mutation')
    args = parser.parse_args()
    try:
        if args.command == 'show':
            result = read(args.directory.expanduser())
        else:
            if not args.confirmed:
                raise ValueError('Explicit user confirmation is required; no changes made')
            result = apply(args.directory.expanduser(), json.load(sys.stdin))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, TypeError, KeyError):
        # Do not print exception text: malformed input can contain private content.
        print(json.dumps({'ok': False, 'error': '操作未完成。请检查确认、输入格式、文件权限及当前 revision；保留原文件，不自动重试覆盖。'}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
