#!/usr/bin/env python3
"""Opt-in local daily snapshots; no network, background collection or advice."""
import argparse
from contextlib import closing
from datetime import date, datetime, timezone
import json
import math
import os
from pathlib import Path
import sqlite3
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


NUMERIC = {
    'sleep_hours': (0, 24), 'exercise_minutes': (0, 1440),
    'steps': (0, None), 'weight_kg': (0, None),
    'energy': (1, 5), 'mood': (1, 5), 'stress': (1, 5),
    'resting_heart_rate_bpm': (1, None), 'hrv_sdnn_ms': (0, None),
    'respiratory_rate_per_min': (0, None), 'oxygen_saturation_percent': (0, 100),
    'wrist_temperature_deviation_c': (None, None),
    'active_energy_kcal': (0, None), 'resting_energy_kcal': (0, None),
    'distance_km': (0, None), 'stand_minutes': (0, 1440),
    'vo2_max_ml_kg_min': (0, None),
}
INTEGER = {'steps', 'energy', 'mood', 'stress'}
TEXT = {'nutrition_note', 'training_note'}
ALLOWED = set(NUMERIC) | TEXT | {'source', 'timezone', 'observed_at', 'meals', 'workouts', 'field_sources'}
MEAL_NUMERIC = {'energy_kcal', 'protein_g', 'carbohydrate_g', 'fat_g', 'fiber_g'}
WORKOUT_NUMERIC = {'duration_minutes', 'distance_km', 'active_energy_kcal'}


def finite_number(value):
    try:
        return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(value)
    except OverflowError:
        return False


def validate_events(events, kind):
    if not isinstance(events, list) or not events or len(events) > 100:
        raise ValueError('餐食或运动须为 1–100 条的列表')
    numeric = MEAL_NUMERIC if kind == 'meals' else WORKOUT_NUMERIC
    required = {'description', 'source', 'estimated'} if kind == 'meals' else {'type', 'source', 'duration_minutes'}
    allowed = numeric | required | {'time', 'note'}
    for event in events:
        if not isinstance(event, dict) or set(event) - allowed or not required <= set(event):
            raise ValueError('餐食或运动条目字段不完整或不受支持')
        for key, value in event.items():
            if key in numeric:
                if not finite_number(value) or value < 0:
                    raise ValueError('餐食或运动数值须为有限非负数字')
                if key == 'duration_minutes' and value > 1440:
                    raise ValueError('单次运动时长超出一天')
            elif key == 'estimated':
                if not isinstance(value, bool):
                    raise ValueError('estimated 必须为布尔值')
            elif key == 'time':
                try:
                    observed = datetime.fromisoformat(value.replace('Z', '+00:00'))
                    if observed.utcoffset() is None:
                        raise ValueError()
                except (ValueError, AttributeError, TypeError):
                    raise ValueError('条目时间须为带偏移 ISO 时间')
            elif not isinstance(value, str) or not value.strip() or len(value) > 2000:
                raise ValueError('条目文字须为非空简短字符串')


def iso_day(value):
    try:
        parsed = date.fromisoformat(value)
    except (ValueError, TypeError):
        raise ValueError('日期必须为 YYYY-MM-DD')
    if parsed.isoformat() != value:
        raise ValueError('日期必须为 YYYY-MM-DD')
    return parsed


def validate(payload):
    if not isinstance(payload, dict) or set(payload) - ALLOWED:
        raise ValueError('记录必须为 JSON 对象，且仅含约定字段')
    for field in ('source', 'timezone'):
        if not isinstance(payload.get(field), str) or not payload[field].strip():
            raise ValueError('source 与 timezone 必填')
        if len(payload[field]) > 200:
            raise ValueError('来源或时区过长')
    try:
        ZoneInfo(payload['timezone'])
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError('timezone 必须是有效 IANA 时区')
    for key, value in payload.items():
        if key in NUMERIC:
            low, high = NUMERIC[key]
            if not finite_number(value):
                raise ValueError('数值必须为有限数字')
            if key in INTEGER and not isinstance(value, int):
                raise ValueError('步数及主观评分必须为整数')
            if (low is not None and value < low) or (high is not None and value > high):
                raise ValueError('数值超出字段允许范围')
            if key == 'weight_kg' and value <= 0:
                raise ValueError('体重必须大于零')
        if key in TEXT and (not isinstance(value, str) or len(value) > 2000):
            raise ValueError('文字记录须为不超过 2000 字符的字符串')
        if key in ('meals', 'workouts'):
            validate_events(value, key)
    if 'field_sources' in payload:
        sources = payload['field_sources']
        if not isinstance(sources, dict):
            raise ValueError('field_sources 须为字段到来源的映射')
        for key, source in sources.items():
            if key not in set(NUMERIC) | TEXT or key not in payload:
                raise ValueError('来源仅可标注实际存在的观测字段')
            if not isinstance(source, str) or not source.strip() or len(source) > 200:
                raise ValueError('字段来源须为简短文字')
    if 'observed_at' in payload:
        try:
            observed = datetime.fromisoformat(payload['observed_at'].replace('Z', '+00:00'))
            if observed.utcoffset() is None:
                raise ValueError()
        except (ValueError, AttributeError, TypeError):
            raise ValueError('observed_at 必须为带偏移的 ISO 时间')
    if not (set(payload) & (set(NUMERIC) | TEXT | {'meals', 'workouts'})):
        raise ValueError('至少提供一个观测字段')
    return payload


def default_store():
    if sys.platform == 'darwin':
        return Path.home() / 'Library/Application Support/WholePersonCompanion/health.sqlite3'
    return Path.home() / '.local/share/whole-person-companion/health.sqlite3'


class Journal:
    def __init__(self, path):
        self.path = Path(path).expanduser().absolute()

    def exists(self):
        if self.path.is_symlink():
            raise ValueError('数据库不可为符号链接')
        if self.path.exists() and not self.path.is_file():
            raise ValueError('数据库路径必须是普通文件')
        return self.path.exists()

    def connect(self, create=False):
        if not self.exists():
            if not create:
                return None
            self.path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
            # Exclusive creation avoids truncating a concurrent creator's file.
            try:
                fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            except FileExistsError:
                self.exists()
            else:
                os.close(fd)
        if os.name == 'posix':
            os.chmod(self.path, 0o600)
        conn = sqlite3.connect(str(self.path), timeout=10)
        try:
            conn.execute('PRAGMA secure_delete=ON')
            conn.execute('BEGIN IMMEDIATE')
            conn.execute('CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
            conn.execute('CREATE TABLE IF NOT EXISTS days (day TEXT PRIMARY KEY, payload TEXT NOT NULL, updated_at TEXT NOT NULL)')
            return conn
        except Exception:
            conn.close()
            raise

    @staticmethod
    def enabled(conn):
        if conn is None:
            return False
        row = conn.execute("SELECT value FROM settings WHERE key='consent'").fetchone()
        return row is not None and row[0] == 'on'

    def status(self):
        conn = self.connect()
        if conn is None:
            return {'consent': False, 'records': 0, 'store': str(self.path)}
        with closing(conn), conn:
            return {'consent': self.enabled(conn),
                    'records': conn.execute('SELECT count(*) FROM days').fetchone()[0],
                    'store': str(self.path)}

    def consent(self, on):
        conn = self.connect(create=on)
        if conn is not None:
            with closing(conn), conn:
                conn.execute("INSERT OR REPLACE INTO settings VALUES ('consent', ?)", ('on' if on else 'off',))
        return {'consent': on, 'existing_records_retained': True}

    def put(self, day, payload):
        iso_day(day)
        validate(payload)
        conn = self.connect()
        if conn is None:
            raise ValueError('尚未启用本地记录；请先取得本人明确同意')
        with closing(conn), conn:
            if not self.enabled(conn):
                raise ValueError('本地记录已关闭，不能写入')
            conn.execute('INSERT OR REPLACE INTO days VALUES (?, ?, ?)',
                         (day, json.dumps(payload, ensure_ascii=False, allow_nan=False),
                          datetime.now(timezone.utc).isoformat()))
        return {'saved_date': day}

    def rows(self, start, end):
        count = (iso_day(end) - iso_day(start)).days + 1
        if not 1 <= count <= 366:
            raise ValueError('查询范围须为 1–366 天')
        conn = self.connect()
        if conn is None:
            return []
        with closing(conn), conn:
            result = conn.execute('SELECT day, payload, updated_at FROM days WHERE day BETWEEN ? AND ? ORDER BY day', (start, end)).fetchall()
        return [dict(date=d, data=json.loads(p), updated_at=t) for d, p, t in result]

    def summary(self, start, end):
        rows = self.rows(start, end)
        fields = {}
        for key in NUMERIC:
            values = [row['data'][key] for row in rows if key in row['data']]
            fields[key] = {'n': len(values), 'mean': sum(values) / len(values) if values else None}
        return {'start': start, 'end': end,
                'window_days': (iso_day(end) - iso_day(start)).days + 1,
                'recorded_days': len(rows), 'metrics': fields,
                'sources': sorted({r['data']['source'] for r in rows}),
                'timezones': sorted({r['data']['timezone'] for r in rows}),
                'meal_entries': sum(len(r['data'].get('meals', [])) for r in rows),
                'workout_entries': sum(len(r['data'].get('workouts', [])) for r in rows),
                'field_sources': {key: sorted({r['data'].get('field_sources', {}).get(key, r['data']['source']) for r in rows if key in r['data']}) for key in NUMERIC},
                'note': '逐项均值为每日快照等权均值；不合计餐食热量或与手表重复运动，缺失不作零，混合时区须核对'}

    def delete(self, day):
        iso_day(day)
        conn = self.connect()
        deleted = 0
        if conn is not None:
            with closing(conn), conn:
                deleted = conn.execute('DELETE FROM days WHERE day=?', (day,)).rowcount
        return {'deleted_records': deleted}

    def purge(self):
        self.exists()
        # Caller must not run purge concurrently with an active writer.
        removed = 0
        for suffix in ('', '-journal', '-wal', '-shm'):
            target = Path(str(self.path) + suffix)
            if target.is_symlink():
                raise ValueError('删除目标不可为符号链接')
        for suffix in ('', '-journal', '-wal', '-shm'):
            target = Path(str(self.path) + suffix)
            if target.exists():
                target.unlink()
                removed += 1
        return {'removed_files': removed, 'consent': False,
                'note': '未删除系统备份、对话或外部副本，不承诺安全擦除'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--store', type=Path, default=default_store())
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('status')
    sub.add_parser('consent').add_argument('state', choices=('on', 'off'))
    sub.add_parser('put').add_argument('--date', required=True)
    for name in ('list', 'summary'):
        query = sub.add_parser(name)
        query.add_argument('--start', required=True)
        query.add_argument('--end', required=True)
    sub.add_parser('delete').add_argument('--date', required=True)
    sub.add_parser('purge')
    args = parser.parse_args()
    journal = Journal(args.store)
    try:
        if args.command == 'status':
            result = journal.status()
        elif args.command == 'consent':
            result = journal.consent(args.state == 'on')
        elif args.command == 'put':
            raw = sys.stdin.read(65537)
            if len(raw) > 65536:
                raise ValueError('输入过大')
            result = journal.put(args.date, json.loads(raw))
        elif args.command == 'list':
            result = journal.rows(args.start, args.end)
        elif args.command == 'summary':
            result = journal.summary(args.start, args.end)
        elif args.command == 'delete':
            result = journal.delete(args.date)
        else:
            result = journal.purge()
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        return 0
    except (ValueError, OSError, sqlite3.Error, OverflowError):
        # Do not echo sensitive input, exception payloads, or SQL parameters.
        print(json.dumps({'error': '操作未完成。检查授权状态、日期、字段范围及文件权限；未回显输入数据。'}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
