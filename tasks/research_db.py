#!/usr/bin/env python3
"""可重建研究查询库。只读权威文件；所有数据库写入仅发生于 build 的临时文件。"""
import argparse
from contextlib import closing
from datetime import date, datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'research_data/pilot.json'
SCHEMA = 'research_data/schema.sql'
DEFAULT_DB = 'var/research/pilot.sqlite3'
VERSION = '1'


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_file(root, path):
    p = Path(path)
    require(not p.is_absolute() and '..' not in p.parts, f'输入路径越界: {path}')
    target = (root / p).resolve()
    require(target.is_relative_to(root.resolve()), f'输入符号链接越界: {path}')
    return target


def json_load(text):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f'重复JSON键: {key}')
            result[key] = value
        return result
    def invalid(value):
        raise ValueError(f'非有限JSON值: {value}')
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid)


def utc(value):
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(parsed.tzinfo is not None, '协议时点必须包含时区')
    # Fixed precision keeps SQLite text ordering correct within the same second.
    return parsed.astimezone(timezone.utc).isoformat(timespec='microseconds').replace('+00:00', 'Z')


def day(value):
    require(date.fromisoformat(value).isoformat() == value, '扫描日期须为YYYY-MM-DD')
    return value


def inputs(root):
    manifest_text = (root / MANIFEST).read_text()
    manifest = json_load(manifest_text)
    require(manifest['schemaVersion'] == int(VERSION), '不支持的清单版本')
    files = {}
    for row in manifest['inputs']:
        path = row['path']
        require(path not in files, f'重复输入: {path}')
        raw = local_file(root, path).read_bytes()
        require(digest(raw) == row['sha256'], f'输入已变化，须审核后更新清单: {path}')
        files[path] = (row['kind'], raw.decode('utf-8'), row['sha256'])
    return manifest, manifest_text, files


def source(db, url):
    require(isinstance(url, str) and re.match(r'^https?://[^\s]+$', url), f'非法来源URL: {url}')
    sid = digest(url)
    db.execute('INSERT OR IGNORE INTO sources(id,url) VALUES(?,?)', (sid, url))
    return sid


def link(db, url, path, locator, role, iid=None, scan=None):
    sid = source(db, url)
    values = (sid, path, locator, role, iid, scan)
    db.execute('INSERT OR IGNORE INTO source_links VALUES(?,?,?,?,?,?,?)', (digest(canonical(values)), *values))
    return sid


def urls(text):
    # These are candidate citation links, not verified independent evidence.
    return sorted(set(u.rstrip('.,;。') for u in re.findall(r'https?://[^\s<>"，；、（）\[\])]+', text)))


def import_scans(db, manifest, files):
    definitions_path = manifest['definitions']
    definitions = json_load(files[definitions_path][1])['items']
    ids = {r['id'] for r in definitions}
    require(len(ids) == len(definitions) == manifest['expectedIndicators'], '指标ID重复或数量不符')
    for row in definitions:
        cid = row['id'].split('-')[0]
        require(re.fullmatch(r'[CD]\d{2}-\d+', row['id']) and re.match(r'^[CD]\d{2}(?!\d)', row['cid'])
                and row['cid'][:3] == cid, '指标ID/CID不一致')
        db.execute('INSERT INTO indicators VALUES(?,?,?,?,?,?)',
                   (row['id'], cid, row['metric'], row['frequency'], definitions_path, canonical(row)))
        for n, url in enumerate(row['urls']):
            link(db, url, definitions_path, f"items/{row['id']}/urls/{n}", 'definition_entrypoint', row['id'])
    prior = {}
    runs = sorted([(json_load(files[p][1]), p) for p in manifest['scans']], key=lambda pair: pair[0]['date'])
    for run, path in runs:
        scan = day(run['date'])
        rows = run['rows']
        require(len(rows) == len(ids) and {r['id'] for r in rows} == ids, f'{scan}: 必须完整且唯一覆盖指标')
        db.execute('INSERT INTO scan_runs VALUES(?,?,?,?)',
                   (scan, path, run.get('scopeNote', '以逐行reviewScope和humanNotes为准；扫描日不是观测日'), canonical(run)))
        for row in rows:
            iid = row['id']
            value = row['disposition']
            require(all(isinstance(value.get(k), str) and value[k] for k in ('reading', 'date', 'status')), f'{iid}: 缺处置字段')
            rid = digest(canonical([iid, value['reading'], value['date'], value['status']]))
            db.execute('INSERT OR IGNORE INTO reading_versions VALUES(?,?,?,?,?,?)',
                       (rid, iid, value['reading'], value['date'], value['status'], scan))
            declared = row.get('changed')
            require(declared is None or type(declared) is bool, 'changed必须为布尔或缺失')
            carried = None if iid not in prior else int(prior[iid] == rid)
            db.execute('INSERT INTO scan_reviews VALUES(?,?,?,?,?,?,?,?,?)',
                       (scan, iid, rid, row['metric'], row['frequency'], row['reviewState'], declared, carried, canonical(row)))
            prior[iid] = rid
            for n, url in enumerate(urls(value['reading'])):
                link(db, url, path, f'rows/{iid}/disposition/reading/url/{n}', 'reading_citation_candidate', iid, scan)
            for n, attempt in enumerate(row.get('sourceRetrieval', [])):
                sid = link(db, attempt['url'], path, f'rows/{iid}/sourceRetrieval/{n}', 'retrieval_attempt', iid, scan)
                db.execute('INSERT INTO fetch_attempts VALUES(?,?,?,?,?,?,?,?,?)',
                           (digest(canonical([scan, iid, n, attempt])), sid, scan, iid, attempt.get('retrievedAtUtc'),
                            attempt.get('outcome'), attempt.get('cacheFile'), attempt.get('sha256'), canonical(attempt)))


def import_protocols(db, manifest, files):
    original = None
    previous_path = None
    versions = sorted([(json_load(files[p][1]), p) for p in manifest['protocols']],
                      key=lambda pair: utc(pair[0].get('amendedAtUtc', pair[0]['registeredAtUtc'])))
    for p, path in versions:
        require(p['id'] == 'MH02-CH01' and p['tranches'] == ['H1', 'H2', 'H3', 'H4'], '试点仅支持已审定Childress四批')
        baseline, delivery = p['baseline'], p['deliveryTest']
        if original is None:
            original = p
            require(p['version'] == 'v1' and 'previousVersion' not in p, '缺少原始协议版本')
        else:
            require(p['previousVersion'] == previous_path, '协议修订链断裂')
            for key in ('id', 'registeredAtUtc', 'baseline', 'deliveryTest', 'acceptanceStates', 'capacityPerTranche', 'contractTotalItMw'):
                require(p[key] == original[key], f'试点修订不得改写冻结字段: {key}')
        require(baseline['reportedLowerBound'] == 50 and baseline['exactCurrentTotal'] is None
                and p['capacityPerTranche'] == 50 and p['contractTotalItMw'] == 200, 'Childress冻结数值不符')
        require(p['acceptanceStates'] == {'H1': 'issuer_reports_accepted', 'H2': None, 'H3': None, 'H4': None}, '未知接受状态不可回填')
        require(all(baseline[k] is None for k in ('actualSuccessfulTasks', 'paidGpuHours', 'trancheCashReceipts')), '新增任务或现金数据须另建观察，不修改基线')
        require(delivery['windowEndLocal'] == '2026-12-31T23:59:59 America/Chicago'
                and delivery['dataCutoffLocal'] == '2027-01-31T23:59:59 Asia/Shanghai', '冻结窗口变更')
        require(not p['migrationTest']['deliveryTestPassImpliesMigration'], 'E1不能代替M1')
        effective = utc(p.get('amendedAtUtc', p['registeredAtUtc']))
        db.execute('INSERT INTO protocols VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                   (p['id'], p['version'], effective, utc(p['registeredAtUtc']), path, p['siteKey'], p['supplier']['name'],
                    p['customer']['name'], baseline['reportedLowerBound'], baseline['exactCurrentTotal'], baseline['reportedOn'],
                    baseline['eventDatePrecision'], int(baseline['independentCustomerAcceptanceDocument']),
                    previous_path, canonical(p)))
        for tranche in p['tranches']:
            accepted = tranche == 'H1'
            db.execute('INSERT INTO tranches VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                       (p['id'], p['version'], tranche, p['capacityPerTranche'], p['acceptanceStates'][tranche],
                        50 if accepted else None, baseline['eventDatePrecision'] if accepted else None,
                        None, None, None, None, None, '同批设备就绪、精确接受日、任务、付费小时和实收未取得；未知不填0'))
        for key in ('deliveryTest', 'migrationTest', 'effectiveTaskTest'):
            t = p[key]
            db.execute('INSERT INTO protocol_tests VALUES(?,?,?,?,?,?,?,?,?)',
                       (p['id'], p['version'], t['id'], t['state'], t.get('windowStart'), t.get('windowEndLocal'),
                        t.get('dataCutoffLocal'), t.get('thresholdItMw'), canonical(t)))
        for n, url in enumerate(p['sourceUrls']):
            sid = link(db, url, path, f'sourceUrls/{n}', 'protocol_reference')
            # The frozen baseline explicitly says all three are issuer IREN materials.
            # Publisher grouping is not document deduplication or customer confirmation.
            db.execute("UPDATE sources SET publisher_group='issuer:IREN', independence_status='issuer_material_not_independent_customer_acceptance' WHERE id=?", (sid,))
        previous_path = path


def import_audits(db, manifest, files):
    records = json_load(files[manifest['auditSnapshot']][1])['records']
    require(len(records) == manifest['expectedAudits'], '审核数量不符')
    for r in records:
        review = files[r['review']][1]
        require(r['sha256'] in review and re.search(r'\b' + re.escape(r['id']) + r'\b', review), '审核对象/哈希不匹配')
        match = re.search(r'^结论[：:]\s*(.+)$', review, re.M)
        require(match is not None, '审核原文缺结论')
        actual_hash = files[r['dossier']][2]
        db.execute('INSERT INTO audits VALUES(?,?,?,?,?,?,?,?,?,?)',
                   (r['id'], r['dossier'], r['review'], r['sha256'], actual_hash, int(r['sha256'] == actual_hash),
                    r['date'], r['scope'], match[1], canonical(r)))


def asset_values(a):
    return (a['id'], digest(a['url']), a['path'], a['sha256'], utc(a['retrievedAt']),
            a.get('publishedOn'), a['transport'], canonical(a))


def observation_values(o):
    return (o['id'], o.get('indicatorId'), o['subject'], o['metric'], canonical(o['value']),
            o['unit'], o['eventPeriod'], o['claimType'], o['sourceAssetId'], o['locator'],
            utc(o['recordedAt']), canonical(o))


def import_evidence(db, root, manifest, files):
    for path in manifest.get('archives', []):
        for a in json_load(files[path][1])['assets']:
            require(digest(local_file(root, a['path']).read_bytes()) == a['sha256'], '归档原件哈希不符: ' + a['path'])
            if a.get('publishedOn'): day(a['publishedOn'])
            source(db, a['url'])
            db.execute('INSERT INTO source_assets VALUES(?,?,?,?,?,?,?,?)', asset_values(a))
    for path in manifest.get('observations', []):
        for o in json_load(files[path][1])['observations']:
            require(o['claimType'] in ('actual', 'guidance', 'contract', 'assessment', 'unknown'), '未知主张性质')
            require(o['value'] is None if o['claimType'] == 'unknown' else o['value'] is not None, '未知必须NULL，实绩必须有值')
            a = db.execute('SELECT retrieved_at,published_on FROM source_assets WHERE id=?', (o['sourceAssetId'],)).fetchone()
            require(a is not None and utc(o['recordedAt']) >= a['retrieved_at'], '登记不能早于取得原件')
            require(not a['published_on'] or utc(o['recordedAt'])[:10] >= a['published_on'], '不得采用未来披露')
            db.execute('INSERT INTO observations VALUES(?,?,?,?,?,?,?,?,?,?,?,?)', observation_values(o))


def observations_query(db, subject=None, as_of=None):
    return {'records': records(db, '''SELECT o.*,a.published_on,a.retrieved_at,a.path,a.sha256,s.url
        FROM observations o JOIN source_assets a ON a.id=o.source_asset_id JOIN sources s ON s.id=a.source_id
        WHERE (? IS NULL OR o.subject=?) AND o.recorded_at<=? ORDER BY o.recorded_at,o.id''',
        (subject, subject, utc(as_of) if as_of else '9999')),
        'boundary': '按本项目登记时点回看，非全市场历史信息集；事件期、披露日和取得时点分列；null未知，预测不是验收。'}


def logical_hash(db):
    payload = []
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    for table in tables:
        rows = [list(r) for r in db.execute(f'SELECT * FROM "{table}"')]
        payload.append([table, sorted(rows, key=canonical)])
    return digest(canonical(payload))


def verify(db):
    require(db.execute('PRAGMA integrity_check').fetchone()[0] == 'ok', 'SQLite完整性失败')
    require(not db.execute('PRAGMA foreign_key_check').fetchall(), '外键检查失败')
    manifest = json_load(db.execute("SELECT value FROM metadata WHERE key='manifest'").fetchone()[0])
    expected_inputs = {r['path']: (r['kind'], r['sha256']) for r in manifest['inputs']}
    actual_inputs = {r[0]: (r[1], r[2]) for r in db.execute('SELECT path,kind,sha256 FROM input_files')}
    require(actual_inputs == expected_inputs, '固定输入缺失或版本失真')
    for path, _, expected, content in db.execute('SELECT * FROM input_files'):
        require(digest(content) == expected, f'原文哈希不符: {path}')
    previous_readings = {}
    first_seen = {}
    for scan, path, _, raw in db.execute('SELECT * FROM scan_runs ORDER BY scan_date'):
        run = json_load(raw)
        require(run == json_load(db.execute('SELECT content FROM input_files WHERE path=?', (path,)).fetchone()[0]), '扫描原文失真')
        rows = list(db.execute('SELECT * FROM review_readings WHERE scan_date=?', (scan,)))
        require(len(rows) == manifest['expectedIndicators'], '扫描行数错误')
        by_id = {r['id']: r for r in run['rows']}
        for r in rows:
            original = by_id[r['indicator_id']]
            require((r['reading'], r['observation_date_raw'], r['status_raw']) == tuple(original['disposition'][k] for k in ('reading', 'date', 'status')), '处置记录失真')
            iid = r['indicator_id']
            expected_id = digest(canonical([iid, r['reading'], r['observation_date_raw'], r['status_raw']]))
            require(r['reading_id'] == expected_id, '读数版本ID失真')
            first_seen.setdefault(expected_id, scan)
            require(r['first_imported_scan'] == first_seen[expected_id], '首次导入扫描日期失真')
            carried = None if iid not in previous_readings else int(previous_readings[iid] == expected_id)
            require(r['carried_from_prior_import'] == carried and r['declared_changed'] == original.get('changed'), '复核/沿用状态失真')
            require((r['metric'], r['frequency'], r['review_state']) == (original['metric'], original['frequency'], original['reviewState']), '复核范围失真')
            previous_readings[iid] = expected_id
            saved = db.execute('SELECT raw_json FROM scan_reviews WHERE scan_date=? AND indicator_id=?', (scan, r['indicator_id'])).fetchone()[0]
            require(json_load(saved) == original, '逐行原文失真')
    definition_rows = json_load(db.execute('SELECT content FROM input_files WHERE path=?', (manifest['definitions'],)).fetchone()[0])['items']
    require({r['id']: r for r in definition_rows} == {r[0]: json_load(r[1]) for r in db.execute('SELECT id,raw_json FROM indicators')}, '指标定义失真')
    for p in db.execute('SELECT * FROM protocols').fetchall():
        original = json_load(db.execute('SELECT content FROM input_files WHERE path=?', (p['input_path'],)).fetchone()[0])
        require(json_load(p['raw_json']) == original, '协议原文失真')
        require(p['effective_at'] == utc(original.get('amendedAtUtc', original['registeredAtUtc'])), '协议时点失真')
        require(p['lower_bound_it_mw'] == original['baseline']['reportedLowerBound'] and p['exact_total_it_mw'] is None, '基线失真')
        tranches = db.execute('SELECT * FROM tranches WHERE protocol_id=? AND version=? ORDER BY tranche', (p['id'], p['version'])).fetchall()
        require([t['tranche'] for t in tranches] == original['tranches'], '批次缺失')
        for t in tranches:
            require(t['acceptance_state'] == original['acceptanceStates'][t['tranche']]
                    and t['contract_it_mw'] == original['capacityPerTranche'], '批次状态失真')
            require(t['accepted_lower_bound_it_mw'] == (50 if t['tranche'] == 'H1' else None), '接受下界失真')
            require(all(t[k] is None for k in ('equipment_ready_at', 'accepted_at', 'successful_tasks', 'paid_gpu_hours', 'cash_receipts')), '未知被改为实绩')
        for key in ('deliveryTest', 'migrationTest', 'effectiveTaskTest'):
            t = db.execute('SELECT * FROM protocol_tests WHERE protocol_id=? AND version=? AND test_id=?', (p['id'], p['version'], original[key]['id'])).fetchone()
            require(t is not None and json_load(t['raw_json']) == original[key], '检验规则失真')
            require(t['state'] == original[key]['state'] and t['original_window_end'] == original[key].get('windowEndLocal')
                    and t['original_data_cutoff'] == original[key].get('dataCutoffLocal'), '原始窗口/状态失真')
    require(db.execute('SELECT count(*) FROM protocols').fetchone()[0] == len(manifest['protocols']), '协议数量失真')
    expected_fetches = []
    for scan, raw in db.execute('SELECT scan_date,raw_json FROM scan_runs'):
        expected_fetches.extend((scan, r['id'], canonical(a)) for r in json_load(raw)['rows'] for a in r.get('sourceRetrieval', []))
    actual_fetches = [tuple(r) for r in db.execute('SELECT scan_date,indicator_id,raw_json FROM fetch_attempts')]
    require(sorted(expected_fetches) == sorted(actual_fetches), '访问尝试失真')
    for sid, url in db.execute('SELECT id,url FROM sources'):
        require(sid == digest(url), '来源URL身份失真')
    for r in db.execute('SELECT * FROM source_links'):
        require(r['id'] == digest(canonical(list(r)[1:])), '来源引用位置失真')
    audit_rows = json_load(db.execute('SELECT content FROM input_files WHERE path=?', (manifest['auditSnapshot'],)).fetchone()[0])['records']
    require({r['id']: r for r in audit_rows} == {r[0]: json_load(r[1]) for r in db.execute('SELECT constraint_id,raw_json FROM audits')}, '审核原文失真')
    for a in db.execute('SELECT * FROM audits').fetchall():
        actual = db.execute('SELECT sha256 FROM input_files WHERE path=?', (a['dossier_path'],)).fetchone()[0]
        require(a['imported_sha256'] == actual and a['matches_imported_version'] == int(actual == a['audited_sha256']), '审核哈希状态失真')
    for key, table, collection, converter in [('archives', 'source_assets', 'assets', asset_values),
                                               ('observations', 'observations', 'observations', observation_values)]:
        expected = []
        for path in manifest.get(key, []):
            raw = db.execute('SELECT content FROM input_files WHERE path=?', (path,)).fetchone()[0]
            expected.extend(converter(row) for row in json_load(raw)[collection])
        require(sorted(expected) == sorted(tuple(row) for row in db.execute(f'SELECT * FROM {table}')), '归档/观察记录失真: ' + table)
    return {'integrity': 'ok', 'foreignKeys': 'ok', 'logicalSha256': logical_hash(db), **summary(db)}


def build(root, output):
    require(not output.is_symlink(), '拒绝通过符号链接覆盖数据库')
    root, output = root.resolve(), output.resolve()
    require(output.suffix == '.sqlite3', '输出须为.sqlite3文件')
    require(not output.exists() or output.read_bytes()[:16] == b'SQLite format 3\x00', '拒绝覆盖非SQLite文件')
    if output.exists():
        with closing(connect(output)) as old:
            name = json_load(old.execute("SELECT value FROM metadata WHERE key='manifest'").fetchone()[0])['name']
            require(name == '307指标与Childress SQLite只读试点', '拒绝覆盖其他用途数据库')
    manifest, manifest_text, files = inputs(root)
    require(output not in {local_file(root, p) for p in files}, '输出不可覆盖输入')
    schema = (root / SCHEMA).read_text()
    importer_sha = digest((root / 'tasks/research_db.py').read_bytes())
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.pilot-', suffix='.sqlite3', dir=output.parent)
    os.close(fd)
    try:
        with closing(sqlite3.connect(tmp)) as db:
            db.row_factory = sqlite3.Row
            db.executescript(schema)
            with db:
                db.executemany('INSERT INTO metadata VALUES(?,?)', [('schemaVersion', VERSION), ('manifest', manifest_text),
                    ('schemaSha256', digest(schema)), ('importerSha256', importer_sha)])
                db.executemany('INSERT INTO input_files VALUES(?,?,?,?)', [(p, kind, sha, text) for p, (kind, text, sha) in sorted(files.items())])
                import_scans(db, manifest, files)
                import_protocols(db, manifest, files)
                import_audits(db, manifest, files)
                import_evidence(db, root, manifest, files)
            result = verify(db)
        # Do not publish a database built from inputs modified during import.
        inputs(root)
        with closing(connect(Path(tmp))) as check:
            require(not freshness(check, root), '导入期间原件或输入变化')
        require(digest((root / MANIFEST).read_text()) == digest(manifest_text), '导入期间清单变化')
        require(digest((root / SCHEMA).read_text()) == digest(schema)
                and digest((root / 'tasks/research_db.py').read_bytes()) == importer_sha, '导入期间代码变化')
        os.replace(tmp, output)
        return {'database': str(output), **result}
    finally:
        Path(tmp).unlink(missing_ok=True)


def connect(path):
    db = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.execute('PRAGMA query_only=ON')
    return db


def records(db, sql, parameters=()):
    return [dict(row) for row in db.execute(sql, parameters)]


def summary(db):
    counts = {table: db.execute(f'SELECT count(*) FROM {table}').fetchone()[0] for table in
              ['indicators', 'scan_runs', 'scan_reviews', 'reading_versions', 'sources', 'fetch_attempts', 'protocols', 'tranches', 'audits', 'source_assets', 'observations']}
    latest = db.execute('SELECT max(scan_date) FROM scan_runs').fetchone()[0]
    return {'counts': counts, 'latestScan': latest, 'latestStatuses': records(db,
        'SELECT status_raw,count(*) AS count FROM review_readings WHERE scan_date=? GROUP BY status_raw ORDER BY status_raw', (latest,)),
        'boundary': '数据库为派生查询层；扫描日不是观测日，来源链接数不是独立证据数，文本变化不是新实绩。'}


def freshness(db, root):
    drift = []
    for p, sha in db.execute('SELECT path,sha256 FROM input_files'):
        target = local_file(root, p)
        if not target.is_file() or digest(target.read_bytes()) != sha:
            drift.append(p)
    for p, sha in db.execute('SELECT path,sha256 FROM source_assets'):
        target = local_file(root, p)
        if not target.is_file() or digest(target.read_bytes()) != sha:
            drift.append(p)
    meta = dict(db.execute('SELECT key,value FROM metadata'))
    for path, expected in [(MANIFEST, digest(meta['manifest'])), (SCHEMA, meta['schemaSha256']), ('tasks/research_db.py', meta['importerSha256'])]:
        if not (root / path).is_file() or digest((root / path).read_bytes()) != expected:
            drift.append(path)
    return drift


def indicator(db, iid, as_of=None, history=False):
    require(db.execute('SELECT 1 FROM indicators WHERE id=?', (iid,)).fetchone(), f'未知指标: {iid}')
    if as_of:
        day(as_of)
    rows = records(db, 'SELECT * FROM review_readings WHERE indicator_id=? AND scan_date<=? ORDER BY scan_date DESC', (iid, as_of or '9999-12-31'))
    return {'indicator': iid, 'asOfScanDate': as_of, 'records': rows if history else rows[:1],
            'boundary': '按已导入扫描快照回看；不代表完整历史信息集。原观测日期保留文本，不从审核日期推算。'}


def difference(db, before, after):
    require(day(before) < day(after), '比较日期须递增')
    for scan in (before, after):
        require(db.execute('SELECT 1 FROM scan_runs WHERE scan_date=?', (scan,)).fetchone(), f'未导入扫描: {scan}')
    rows = records(db, '''SELECT a.indicator_id, a.status_raw AS before_status,b.status_raw AS after_status,
        a.observation_date_raw AS before_date,b.observation_date_raw AS after_date,
        a.reading AS before_reading,b.reading AS after_reading,b.declared_changed
        FROM review_readings a JOIN review_readings b USING(indicator_id)
        WHERE a.scan_date=? AND b.scan_date=? AND a.reading_id<>b.reading_id ORDER BY a.indicator_id''', (before, after))
    declared = db.execute('SELECT sum(declared_changed) FROM scan_reviews WHERE scan_date=?', (after,)).fetchone()[0]
    return {'from': before, 'to': after, 'textDispositionDifferences': len(rows), 'sourceDeclaredChanged': declared, 'records': rows,
            'boundary': '文本/日期/状态差异不等于产业新读数。源文件changed按其原比较基准记录，两种计数不可互换。'}


def childress(db, as_of=None, version=None):
    require(not (as_of and version), '版本与时点不能同时指定')
    if version:
        row = db.execute('SELECT * FROM protocols WHERE version=?', (version,)).fetchone()
        require(row is not None, '未知协议版本')
    else:
        row = db.execute('SELECT * FROM protocols WHERE effective_at<=? ORDER BY effective_at DESC LIMIT 1', (utc(as_of) if as_of else '9999',)).fetchone()
    if row is None:
        return {'asOf': as_of, 'protocol': None, 'boundary': '该时点尚无已导入登记版本；不能倒填后来的基线。'}
    keys = (row['id'], row['version'])
    return {'protocol': dict(row), 'tranches': records(db, 'SELECT * FROM tranches WHERE protocol_id=? AND version=? ORDER BY tranche', keys),
            'tests': records(db, 'SELECT * FROM protocol_tests WHERE protocol_id=? AND version=? ORDER BY test_id', keys),
            'boundary': '这是冻结协议快照，不是今天的接受进度。50为下界，200为目标；NULL未知不等于0；E1不推出M1/Q1。'}


def sources_query(db, iid=None):
    if iid:
        require(db.execute('SELECT 1 FROM indicators WHERE id=?', (iid,)).fetchone(), '未知指标')
    return records(db, '''SELECT s.id,s.url,s.publisher_group,s.independence_status,count(*) AS references_count,
        group_concat(DISTINCT l.role) AS roles FROM sources s JOIN source_links l ON l.source_id=s.id
        WHERE (? IS NULL OR l.indicator_id=?) GROUP BY s.id ORDER BY s.url''', (iid, iid))


def cache_audit(db, root=ROOT):
    rows = records(db, 'SELECT DISTINCT cache_path,expected_sha256 FROM fetch_attempts WHERE cache_path IS NOT NULL ORDER BY cache_path,expected_sha256')
    counts = {'missing': 0, 'hash_match': 0, 'hash_mismatch': 0, 'no_expected_hash': 0}
    for row in rows:
        p = Path(row['cache_path'])
        if not p.is_absolute():
            p = local_file(root, row['cache_path'])
        state = 'missing' if not p.is_file() else 'no_expected_hash' if not row['expected_sha256'] else 'hash_match' if digest(p.read_bytes()) == row['expected_sha256'] else 'hash_mismatch'
        row['state'] = state
        counts[state] += 1
    return {'counts': counts, 'records': rows, 'boundary': '仅检查原缓存路径；缺失不代表其他归档位置没有副本。不会抓取外网或宣称原件已归档。'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--db', type=Path, help='默认为仓库var/research/pilot.sqlite3')
    parser.add_argument('--allow-stale', action='store_true', help='显式查询旧快照，同时输出漂移警告')
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('build', 'verify', 'summary', 'audits', 'cache-audit'):
        sub.add_parser(name)
    for name in ('indicator', 'history'):
        p = sub.add_parser(name); p.add_argument('id'); p.add_argument('--as-of')
    p = sub.add_parser('diff'); p.add_argument('--from', dest='before', required=True); p.add_argument('--to', dest='after', required=True)
    p = sub.add_parser('childress'); g = p.add_mutually_exclusive_group(); g.add_argument('--as-of'); g.add_argument('--version')
    p = sub.add_parser('sources'); p.add_argument('--indicator')
    p = sub.add_parser('observations'); p.add_argument('--subject'); p.add_argument('--as-of')
    args = parser.parse_args(argv)
    root = args.root.resolve(); path = args.db or root / DEFAULT_DB
    try:
        if args.command == 'build':
            result = build(root, path)
        else:
            with closing(connect(path)) as db:
                drift = freshness(db, root)
                require(not drift or args.allow_stale, '查询库输入已变化；先审核清单并重建，或显式--allow-stale: ' + ', '.join(drift))
                if args.command == 'verify': result = verify(db)
                elif args.command == 'summary': result = summary(db)
                elif args.command in ('indicator', 'history'): result = indicator(db, args.id, args.as_of, args.command == 'history')
                elif args.command == 'diff': result = difference(db, args.before, args.after)
                elif args.command == 'childress': result = childress(db, args.as_of, args.version)
                elif args.command == 'sources': result = sources_query(db, args.indicator)
                elif args.command == 'observations': result = observations_query(db, args.subject, args.as_of)
                elif args.command == 'cache-audit': result = cache_audit(db, root)
                else: result = records(db, 'SELECT * FROM audits ORDER BY constraint_id')
                result = {'inputDrift': drift, 'result': result}
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, IndexError, OSError, sqlite3.Error) as error:
        print(f'研究查询库错误: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
