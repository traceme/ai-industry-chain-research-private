"""真实增量的时间隔离、原件完整性与冻结协议回归。"""
from contextlib import closing
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import research_db as rdb


class IncrementTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'repo'
        self.root.mkdir()
        manifest = json.loads((rdb.ROOT / rdb.MANIFEST).read_text())
        names = [rdb.MANIFEST, rdb.SCHEMA, 'tasks/research_db.py', *[r['path'] for r in manifest['inputs']]]
        for path in manifest.get('archives', []):
            names += [a['path'] for a in json.loads((rdb.ROOT / path).read_text())['assets']]
        for name in names:
            dest = self.root / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(rdb.ROOT / name, dest)
        self.dbpath = self.root / rdb.DEFAULT_DB
        rdb.build(self.root, self.dbpath)

    def test_observations_do_not_leak_back_in_time(self):
        with closing(rdb.connect(self.dbpath)) as db:
            self.assertEqual(rdb.observations_query(db, as_of='2026-11-03T23:59:59Z')['records'], [])
            rows = rdb.observations_query(db, 'MH02-CH01/H4', as_of='2026-11-05T23:59:59Z')['records']
            self.assertEqual(len(rows), 3)
            unknown = [r for r in rows if r['claim_type'] == 'unknown']
            self.assertEqual([json.loads(r['value_json']) for r in unknown], [None, None])
            current = rdb.observations_query(db, 'MH02-CH01/H4')['records']
            self.assertEqual(len(current), 6)
            prior = rdb.observations_query(db, 'MH02-CH01/H4', as_of='2026-11-06T23:59:59Z')['records']
            self.assertEqual(len(prior), 5)
            self.assertTrue(all(json.loads(r['value_json']) is None
                                for r in current if r['claim_type'] == 'unknown'))
            before = rdb.observations_query(db, as_of='2026-11-05T23:59:59Z')['records']
            self.assertEqual(len(before), 32)
            self.assertFalse(any(r['id'].startswith('20261106-') for r in before))
            yesterday = rdb.observations_query(db, as_of='2026-11-06T23:59:59Z')['records']
            self.assertEqual(len(yesterday), 53)
            self.assertFalse(any(r['id'].startswith('20261107-') for r in yesterday))
            before_c49 = rdb.observations_query(db, as_of='2026-11-07T23:59:59Z')['records']
            self.assertEqual(len(before_c49), 72)
            self.assertFalse(any(r['id'].startswith('20261108-') for r in before_c49))
            protocol = rdb.childress(db, version='v1')
            self.assertIsNone(protocol['tranches'][3]['acceptance_state'])
            self.assertIsNone(protocol['tranches'][3]['cash_receipts'])
            self.assertEqual(protocol['protocol']['lower_bound_it_mw'], 50)

    def test_engineering_and_future_delivery_do_not_overwrite_acceptance(self):
        with closing(rdb.connect(self.dbpath)) as db:
            rows = rdb.observations_query(db)['records']
            new = {r['id']: r for r in rows if r['id'].startswith('20261107-')}
            self.assertEqual(new['20261107-003']['claim_type'], 'guidance')
            self.assertIn('coming weeks', json.loads(new['20261107-003']['value_json']))
            for ident in ['20261107-001', '20261107-002']:
                self.assertEqual(new[ident]['claim_type'], 'actual')
            for version in ['v1', 'v1.1']:
                protocol = rdb.childress(db, version=version)
                for tranche in protocol['tranches'][1:]:
                    self.assertIsNone(tranche['acceptance_state'])
                    self.assertIsNone(tranche['cash_receipts'])

    def test_archive_tamper_refuses_query_and_rebuild_preserves_old_db(self):
        before = self.dbpath.read_bytes()
        with closing(rdb.connect(self.dbpath)) as db:
            path = db.execute('SELECT path FROM source_assets ORDER BY id LIMIT 1').fetchone()[0]
            (self.root / path).write_bytes(b'changed source')
            self.assertIn(path, rdb.freshness(db, self.root))
        with self.assertRaisesRegex(ValueError, '归档原件哈希'):
            rdb.build(self.root, self.dbpath)
        self.assertEqual(self.dbpath.read_bytes(), before)

    def test_observation_tamper_detected(self):
        import sqlite3
        with closing(sqlite3.connect(self.dbpath)) as db:
            with db:
                db.execute("UPDATE observations SET value_json='0' WHERE claim_type='unknown'")
        with closing(rdb.connect(self.dbpath)) as db:
            with self.assertRaisesRegex(ValueError, '观察记录失真'):
                rdb.verify(db)

    def test_historical_scans_unchanged(self):
        with closing(rdb.connect(self.dbpath)) as db:
            d = rdb.difference(db, '2026-10-21', '2026-10-24')
            self.assertEqual(d['textDispositionDifferences'], 39)
            self.assertEqual(d['sourceDeclaredChanged'], 20)
            self.assertEqual(db.execute('SELECT sum(matches_imported_version) FROM audits').fetchone()[0], 26)

    def test_complete_increment_and_snapshot_boundary(self):
        with closing(rdb.connect(self.dbpath)) as db:
            s = rdb.summary(db)
            self.assertEqual(s['counts']['scan_runs'], 3)
            self.assertEqual(s['counts']['scan_reviews'], 921)
            self.assertEqual(s['counts']['source_assets'], 81)
            self.assertEqual(s['counts']['observations'], 75)
            self.assertEqual(s['latestScan'], '2026-11-04')
            self.assertEqual({r['status_raw']: r['count'] for r in s['latestStatuses']},
                             {'有读数': 21, '部分读数': 249, '本周未取': 37})
            d = rdb.difference(db, '2026-10-24', '2026-11-04')
            self.assertEqual(d['textDispositionDifferences'], 43)
            self.assertEqual(d['sourceDeclaredChanged'], 43)
            old = rdb.indicator(db, 'C19-8', as_of='2026-11-03')['records'][0]
            new = rdb.indicator(db, 'C19-8')['records'][0]
            self.assertEqual(old['status_raw'], '季度待发布')
            self.assertEqual(new['status_raw'], '有读数')

    def test_relative_archive_cache_uses_repository_root(self):
        with closing(rdb.connect(self.dbpath)) as db:
            rows = rdb.cache_audit(db, self.root)['records']
            archived = [r for r in rows if r['cache_path'].startswith('sources/archive/2026-11-04-weekly/')]
            self.assertTrue(archived)
            self.assertTrue(all(r['state'] == 'hash_match' for r in archived))

    def test_subsecond_knowledge_boundary(self):
        with closing(rdb.connect(self.dbpath)) as db:
            first = db.execute('SELECT min(recorded_at) FROM observations').fetchone()[0]
            self.assertNotEqual(first[19:], '.000000Z')
            # A cutoff at the start of the second must not include later fractions.
            self.assertEqual(rdb.observations_query(db, as_of=first[:19] + 'Z')['records'], [])
            self.assertTrue(rdb.observations_query(db, as_of=first)['records'])


if __name__ == '__main__':
    unittest.main()
