"""研究查询层的真实输入、失败原子性、历史时点与未知语义测试。"""
from contextlib import closing
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import research_db as rdb


class ResearchDbTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name) / 'repo'
        cls.root.mkdir()
        # Frozen baseline fixtures keep historical expectations independent of later scans.
        manifest = json.loads((rdb.ROOT / 'research_data/pilot-baseline-2026-11-03.json').read_text())
        for name in [rdb.MANIFEST, rdb.SCHEMA, 'tasks/research_db.py', *[r['path'] for r in manifest['inputs']]]:
            target = cls.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(rdb.ROOT / name, target)
        (cls.root / rdb.MANIFEST).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
        cls.path = Path(cls.temp.name) / 'pilot.sqlite3'
        cls.result = rdb.build(cls.root, cls.path)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_complete_roundtrip_and_integrity(self):
        with closing(rdb.connect(self.path)) as db:
            result = rdb.verify(db)
            self.assertEqual(result['counts']['indicators'], 307)
            self.assertEqual(result['counts']['scan_reviews'], 614)
            self.assertEqual(result['counts']['reading_versions'], 346)
            self.assertEqual(result['counts']['fetch_attempts'], 675)
            self.assertEqual(result['counts']['audits'], 26)
            self.assertEqual(rdb.freshness(db, self.root), [])

    def test_delete_and_rebuild_same_logical_content(self):
        other = Path(self.temp.name) / 'rebuild.sqlite3'
        first = rdb.build(self.root, other)
        other.unlink()
        second = rdb.build(self.root, other)
        self.assertEqual(first['logicalSha256'], second['logicalSha256'])
        self.assertEqual(second['logicalSha256'], self.result['logicalSha256'])

    def test_read_only_connection_rejects_write(self):
        with closing(rdb.connect(self.path)) as db:
            with self.assertRaises(sqlite3.OperationalError):
                db.execute('DELETE FROM scan_reviews')

    def test_read_only_uri_handles_special_path_and_never_creates_missing_database(self):
        target = Path(self.temp.name) / '研究 #1?.sqlite3'
        shutil.copyfile(self.path, target)
        with closing(rdb.connect(target)) as db:
            self.assertEqual(db.execute('SELECT count(*) FROM indicators').fetchone()[0], 307)
            # Even disabling the SQL guard must not defeat the file-level read-only mode.
            db.execute('PRAGMA query_only=OFF')
            with self.assertRaises(sqlite3.OperationalError):
                db.execute('DELETE FROM scan_reviews')
        target.unlink()
        with self.assertRaises(sqlite3.OperationalError):
            rdb.connect(target)
        self.assertFalse(target.exists())

    def test_foreign_keys_and_unique_keys(self):
        with closing(sqlite3.connect(':memory:')) as db:
            db.executescript((self.root / rdb.SCHEMA).read_text())
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO scan_runs VALUES('2026-01-01','missing','scope','{}')")
            db.execute("INSERT INTO metadata VALUES('key','value')")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO metadata VALUES('key','another')")

    def test_review_date_does_not_overwrite_old_observation(self):
        with closing(rdb.connect(self.path)) as db:
            rows = rdb.indicator(db, 'C01-1', history=True)['records']
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]['reading_id'], rows[1]['reading_id'])
            self.assertEqual(rows[0]['carried_from_prior_import'], 1)
            self.assertIn('2026-08-26', rows[0]['observation_date_raw'])
            self.assertNotEqual(rows[0]['scan_date'], rows[0]['observation_date_raw'])
            self.assertIsNone(rows[1]['carried_from_prior_import'])

    def test_scan_asof_no_future_backfill(self):
        with closing(rdb.connect(self.path)) as db:
            self.assertEqual(rdb.indicator(db, 'C01-1', '2026-10-20')['records'], [])
            self.assertEqual(rdb.indicator(db, 'C01-1', '2026-10-22')['records'][0]['scan_date'], '2026-10-21')
            with self.assertRaises(ValueError): rdb.indicator(db, 'C99-999')
            with self.assertRaises(ValueError): rdb.indicator(db, 'C01-1', '2026-02-30')

    def test_text_change_is_not_new_evidence_count(self):
        with closing(rdb.connect(self.path)) as db:
            diff = rdb.difference(db, '2026-10-21', '2026-10-24')
            self.assertEqual(diff['textDispositionDifferences'], 39)
            self.assertEqual(diff['sourceDeclaredChanged'], 20)
            self.assertIn('不可互换', diff['boundary'])
            with self.assertRaises(ValueError): rdb.difference(db, '2026-10-20', '2026-10-24')

    def test_latest_statuses_are_preserved(self):
        with closing(rdb.connect(self.path)) as db:
            statuses = {r['status_raw']: r['count'] for r in rdb.summary(db)['latestStatuses']}
            self.assertEqual(statuses, {'有读数': 24, '部分读数': 245, '本周未取': 37, '季度待发布': 1})

    def test_childress_null_lower_bound_and_windows(self):
        with closing(rdb.connect(self.path)) as db:
            result = rdb.childress(db)
            p = result['protocol']
            self.assertEqual(p['lower_bound_it_mw'], 50)
            self.assertIsNone(p['exact_total_it_mw'])
            self.assertEqual(p['event_period'], '2026-08')
            self.assertEqual(p['independent_customer_confirmation'], 0)
            for t in result['tranches'][1:]:
                self.assertIsNone(t['acceptance_state'])
                self.assertIsNone(t['accepted_lower_bound_it_mw'])
                self.assertIsNone(t['cash_receipts'])
            e1 = next(t for t in result['tests'] if t['test_id'] == 'E1')
            self.assertEqual(e1['original_window_end'], '2026-12-31T23:59:59 America/Chicago')
            self.assertEqual(e1['original_data_cutoff'], '2027-01-31T23:59:59 Asia/Shanghai')
            self.assertEqual(e1['threshold_it_mw'], 200)

    def test_childress_revision_time_and_registered_boundary(self):
        with closing(rdb.connect(self.path)) as db:
            self.assertIsNone(rdb.childress(db, '2026-10-22T02:00:00Z')['protocol'])
            first = rdb.childress(db, '2026-10-22T10:05:00+08:00')
            self.assertEqual(first['protocol']['version'], 'v1')
            self.assertEqual(rdb.childress(db, '2026-10-22T02:13:00Z')['protocol']['version'], 'v1.1')
            self.assertNotIn('rejectionClarification', json.loads(next(t for t in first['tests'] if t['test_id'] == 'M1')['raw_json']))
            with self.assertRaises(ValueError): rdb.childress(db, '2026-10-22T02:05:00')
            with self.assertRaises(ValueError): rdb.childress(db, version='v999')

    def test_sources_do_not_invent_independent_confirmations(self):
        with closing(rdb.connect(self.path)) as db:
            grouped = db.execute("SELECT count(*) FROM sources WHERE publisher_group='issuer:IREN'").fetchone()[0]
            self.assertEqual(grouped, 3)
            self.assertGreater(db.execute("SELECT count(*) FROM sources WHERE independence_status='unassessed'").fetchone()[0], 0)
            refs = rdb.sources_query(db, 'C01-1')
            self.assertTrue(refs)
            self.assertTrue(all(r['independence_status'] == 'unassessed' for r in refs))

    def test_audit_verdict_and_current_hash_preserved(self):
        with closing(rdb.connect(self.path)) as db:
            rows = rdb.records(db, 'SELECT * FROM audits')
            self.assertEqual(len(rows), 26)
            self.assertTrue(all(r['matches_imported_version'] == 1 for r in rows))
            self.assertTrue(all(r['verdict'].startswith('有保留') for r in rows))

    def test_stale_inputs_detected_and_failed_build_preserves_database(self):
        path = self.root / 'tasks/results/weekly-2026-10-24-row-review.json'
        original = path.read_bytes()
        before = self.path.read_bytes()
        try:
            path.write_bytes(original + b'\n')
            with closing(rdb.connect(self.path)) as db:
                self.assertIn(str(path.relative_to(self.root)), rdb.freshness(db, self.root))
            with self.assertRaisesRegex(ValueError, '输入已变化'): rdb.build(self.root, self.path)
            self.assertEqual(self.path.read_bytes(), before)
            cmd = [sys.executable, str(self.root / 'tasks/research_db.py'), '--root', str(self.root), '--db', str(self.path)]
            rejected = subprocess.run([*cmd, 'summary'], capture_output=True, text=True)
            self.assertEqual(rejected.returncode, 2)
            allowed = subprocess.run([*cmd, '--allow-stale', 'summary'], capture_output=True, text=True)
            self.assertEqual(allowed.returncode, 0)
            self.assertTrue(json.loads(allowed.stdout)['inputDrift'])
        finally:
            path.write_bytes(original)

    def bad_import(self, path, mutate):
        source = self.root / path
        manifest_path = self.root / rdb.MANIFEST
        raw, manifest_raw = source.read_bytes(), manifest_path.read_bytes()
        before = self.path.read_bytes()
        try:
            value = json.loads(raw); mutate(value)
            source.write_text(json.dumps(value, ensure_ascii=False))
            manifest = json.loads(manifest_raw)
            next(r for r in manifest['inputs'] if r['path'] == path)['sha256'] = rdb.digest(source.read_bytes())
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False))
            with self.assertRaises((ValueError, sqlite3.IntegrityError)): rdb.build(self.root, self.path)
            self.assertEqual(self.path.read_bytes(), before)
            self.assertEqual(list(self.path.parent.glob('.pilot-*')), [])
        finally:
            source.write_bytes(raw); manifest_path.write_bytes(manifest_raw)

    def test_duplicate_scan_id_rejected(self):
        self.bad_import('tasks/results/weekly-2026-10-24-row-review.json', lambda d: d['rows'].__setitem__(1, d['rows'][0]))

    def test_unknown_cannot_be_zeroed(self):
        self.bad_import('tasks/results/research-2026-10-22-childress-protocol-v1-1.json', lambda d: d['baseline'].__setitem__('exactCurrentTotal', 0))

    def test_frozen_window_cannot_be_rewritten(self):
        self.bad_import('tasks/results/research-2026-10-22-childress-protocol-v1-1.json', lambda d: d['deliveryTest'].__setitem__('windowEndLocal', '2027-03-31T23:59:59 America/Chicago'))

    def test_revision_parent_cannot_be_lost(self):
        self.bad_import('tasks/results/research-2026-10-22-childress-protocol-v1-1.json', lambda d: d.__setitem__('previousVersion', 'missing.json'))

    def test_duplicate_keys_and_path_escape_rejected(self):
        with self.assertRaises(ValueError): rdb.json_load('{"value":0,"value":1}')
        with self.assertRaises(ValueError): rdb.json_load('{"value":NaN}')
        with self.assertRaises(ValueError): rdb.local_file(self.root, '../outside')

    def test_no_overwrite_of_unrelated_files_or_database(self):
        target = Path(self.temp.name) / 'unrelated.sqlite3'
        target.write_text('original')
        with self.assertRaises(ValueError): rdb.build(self.root, target)
        self.assertEqual(target.read_text(), 'original')
        target.unlink()
        with closing(sqlite3.connect(target)) as db:
            db.execute('CREATE TABLE private_data(value TEXT)')
        before = target.read_bytes()
        with self.assertRaises(sqlite3.Error): rdb.build(self.root, target)
        self.assertEqual(target.read_bytes(), before)

    def test_output_symlink_rejected(self):
        link = Path(self.temp.name) / 'link.sqlite3'
        link.symlink_to(self.path)
        try:
            with self.assertRaisesRegex(ValueError, '符号链接'): rdb.build(self.root, link)
        finally:
            link.unlink()

    def test_verify_detects_unknown_and_review_state_corruption(self):
        target = Path(self.temp.name) / 'tampered.sqlite3'
        for sql in ["UPDATE tranches SET cash_receipts='0' WHERE tranche='H2'",
                    "UPDATE scan_reviews SET carried_from_prior_import=0 WHERE scan_date='2026-10-24' AND indicator_id='C01-1'",
                    "DELETE FROM input_files WHERE path='tasks/review-index.md'",
                    "UPDATE sources SET url='https://example.com/changed' WHERE id=(SELECT id FROM sources ORDER BY id LIMIT 1)",
                    "UPDATE protocols SET exact_total_it_mw=50"]:
            shutil.copyfile(self.path, target)
            with closing(sqlite3.connect(target)) as db:
                with db:
                    db.execute(sql)
            with closing(rdb.connect(target)) as db:
                with self.assertRaises(ValueError): rdb.verify(db)

    def test_cache_archive_status_not_retrieval_success(self):
        with closing(rdb.connect(self.path)) as db:
            report = rdb.cache_audit(db)
            self.assertEqual(sum(report['counts'].values()), len(report['records']))
            self.assertIn('其他归档', report['boundary'])
            self.assertTrue(all(r['state'] in report['counts'] for r in report['records']))

    def test_cli_smoke(self):
        base = [sys.executable, str(self.root / 'tasks/research_db.py'), '--root', str(self.root), '--db', str(self.path)]
        for command in [['verify'], ['summary'], ['indicator','C03-3'], ['history','C03-3'],
                        ['diff','--from','2026-10-21','--to','2026-10-24'], ['childress','--version','v1'],
                        ['sources','--indicator','C03-3'], ['audits'], ['cache-audit']]:
            with self.subTest(command=command):
                result = subprocess.run([*base, *command], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout)['inputDrift'], [])


if __name__ == '__main__':
    unittest.main()
