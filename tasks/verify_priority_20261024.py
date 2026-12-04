"""Offline acceptance for the October 24 research package; no live facts inferred.

Checks current files against the pre-work snapshot and archived originals.
A passing technical report explicitly does not close missing industry evidence.
"""
from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

from weekly_20261024_eia import analyze

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'tasks/results'
CHECKS = []


def read(path):
    return (ROOT / path).read_text()


def data(name):
    return json.loads((RESULTS / f'{name}.json').read_text())


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def check(name, passed, detail=None):
    CHECKS.append({'name': name, 'passed': bool(passed), 'detail': detail})


def rows(text, pattern=r'[CD]\d+-\d+'):
    return [[c.strip() for c in line.strip().strip('|').split('|')]
            for line in text.splitlines() if re.match(r'^\|\s*' + pattern + r'\s*\|', line)]


def main():
    baseline = data('priority-2026-10-24-baseline')
    allowed = set('''constraints/C32-silicon-photonics-tfln.md
constraints/C37-connectors-copper-cable.md
constraints/_register.md
constraints/_status.md
docs/NEXT-PHASE.md
docs/PHASE.md
docs/PROJECT-OVERVIEW.md
handoff.md
reviews/2026-10-23-spm-filtration-product-card.md
reviews/2026-10-23-yieldstar1390-product-card.md
signals/_delivery-ledger.md
signals/_evidence-series.md
signals/_focus-cards.md
signals/_funding-quality.md
signals/_regional-power.md
signals/_scan-list.md
signals/_weekly-status.md
tasks/review-index.md
site/tests/audit-index.test.mjs'''.splitlines())
    protected = {p: sha for p, sha in baseline['sha256'].items() if p not in allowed}
    mismatches = [p for p, sha in protected.items() if not (ROOT / p).exists() or digest(p) != sha]
    check('pre-work snapshot protection: historical audits, P14/P15, images, protocols, AGENTS', not mismatches,
          {'files': len(protected), 'mismatches': mismatches})
    original_register = subprocess.check_output(['git', 'show', baseline['baseCommit'] + ':constraints/_register.md'], cwd=ROOT, text=True)
    old_register, new_register = rows(original_register, r'C\d+'), rows(read('constraints/_register.md'), r'C\d+')
    check('84 register identities, stages, grades and admission preserved', len(new_register) == 84 and
          [r[:9] for r in old_register] == [r[:9] for r in new_register])

    before = {r['id']: r for r in data('weekly-2026-10-24-baseline')['rows']}
    raw = rows(read('signals/_scan-list.md'))
    live = {r[0]: r for r in raw}
    review = data('weekly-2026-10-24-row-review')
    review_rows = {r['id']: r for r in review['rows']}
    check('307 unique live and reviewed IDs', len(raw) == len(live) == len(review['rows']) == 307 and
          set(live) == set(before) == set(review_rows))
    fields = ['id', 'group', 'metric', 'sources', 'frequency', 'trigger', 'reading', 'date', 'panel', 'status']
    drift, disposition_errors, changed = [], [], []
    for key, row in live.items():
        b, v = before[key], review_rows[key]
        if len(row) != 10 or any(row[i] != b[fields[i]] for i in [0, 1, 2, 3, 4, 5, 8, 9]):
            drift.append(key)
        actual_changed = row[6:8] != [b['reading'], b['date']]
        if actual_changed:
            changed.append(key)
        if (v['disposition'] != {'reading': row[6], 'date': row[7], 'status': row[9]} or
                v['previousReading'] != b['reading'] or v['previousReadingDate'] != b['date'] or
                v['previousStatus'] != b['status'] or v['changed'] != actual_changed or
                v['reviewState'] != 'reviewed' or not v['currentFinding'] or not v['humanNotes']):
            disposition_errors.append(key)
    check('scope, triggers, status and panel fields unchanged', not drift, drift)
    check('row decisions agree with baseline and live readings', not disposition_errors, disposition_errors)
    check('20 changes and 287 retained, including preserved BE additions', len(changed) == 20 and
          all(k not in changed for k in ['C48-7', 'C52-6', 'C52-9']), {'changed': changed, 'retained': 307-len(changed)})
    counts = dict(Counter(r[9] for r in raw))
    check('reading status counts', counts == review['readingStatusCounts'] ==
          {'有读数': 24, '部分读数': 245, '本周未取': 37, '季度待发布': 1}, counts)
    a, b = [read(f'signals/2026-10-24-scan-{part}.md') for part in ['a', 'b']]
    ids = [r[0] for text in [a, b] for r in rows(text)]
    check('A/B cover all 307 IDs once', len(rows(a)) == 236 and len(rows(b)) == 71 and len(set(ids)) == 307 and set(ids) == set(live))
    panels = [text.split('## 本周面板\n', 1)[1].split('## 阶段变动候选', 1)[0] for text in [a, b]]
    check('ten panels identical in A/B', panels[0] == panels[1] and len(re.findall(r'^### ', panels[0], re.M)) == 10)
    triggers = re.findall(r'^### (T\d)：(.+)$', b, re.M)
    check('seven triggers preserve unknown and historical boundaries', triggers ==
          [(f'T{i}', '不可判定') for i in range(1, 7)] + [('T7', '触发（历史事项沿用）')])
    source_review = data('weekly-2026-10-24-source-review')
    groups = {g['cid'] for g in source_review['groupSearches']}
    check('58 search groups cover every row; four failed attempts excluded', len(groups) == 58 and
          all(r['searchGroup'] in groups for r in review_rows.values()) and source_review['invalidAttempts'] == [9, 10, 11, 12])

    audit = data('current-audit-2026-10-24-priority')
    errors = []
    index = read('tasks/review-index.md')
    for r in audit['records']:
        body = read(r['review'])
        if (digest(r['dossier']) != r['sha256'] or r['sha256'] not in body or
                r['sha256'] not in index or r['review'] not in index or r['verdict'] not in body):
            errors.append(r['id'])
    check('26 current dossier hashes, review texts and index match', len(audit['records']) == 26 and not errors, errors)
    check('no unqualified audit pass; C32/C37 v3, six v2 and eighteen v1', audit['currentUnqualifiedPass'] == 0 and
          all(r['verdict'].startswith('有保留') for r in audit['records']) and
          Counter(r.get('reviewVersion', 1) for r in audit['records']) == {1: 18, 2: 6, 3: 2})

    archives = []
    scan_manifest = json.loads(read('sources/archive/2026-10-24-scan/manifest.json'))
    for f in scan_manifest['files']:
        path = 'sources/archive/2026-10-24-scan/' + f['name']
        archives.append((path, f['sha256'], f['bytes']))
    text_manifest = json.loads(read('sources/archive/2026-10-24-priority/text-manifest.json'))
    archives += [(f['path'], f['sha256'], f['bytes']) for f in text_manifest['files']]
    errors = [p for p, sha, size in archives if digest(p) != sha or (ROOT / p).stat().st_size != size]
    check('21 scan originals and 37 priority responses archived without alteration', len(archives) == 58 and not errors and
          not text_manifest['missingCaches'], errors)
    expected_binary = {
        'ercot-september.pdf': '1df610adc6d8ab045ad4b82a0ab5bd2e1d5c5ae3a35f40cb5bede58adb8acb26',
        'ercot-september-operations.docx': 'eb2c668ef2cfa4f0e39aaec0cc85e2459129112b0e90c3b056bdf44d122179b1',
        'nerc-oct-llwg.pdf': '09afe79b3cbdc0a6aab9437b4fe7ca4440e18f011a1d69c467ad7f5524109cd0',
        'ercot-overview-page13.png': 'a6a556b5fda2d5dc5a1fc3443918629f11fb856da8bbb5e3e4cee5a452400457',
    }
    check('ERCOT original binaries and inspected chart retained', all(digest('sources/archive/2026-10-24-priority/'+p) == sha for p, sha in expected_binary.items()))
    recomputed = analyze()
    check('EIA all seven sheets and keyed month comparison reproduce exactly', recomputed == data('weekly-2026-10-24-eia'), recomputed['checks'])
    prices = {}
    for model, tag in [('deepseek', 'relace'), ('openai', 'openai'), ('anthropic', 'anthropic')]:
        endpoints = json.loads(read(f'sources/archive/2026-10-24-scan/{model}-endpoints.txt'))['data']['endpoints']
        chosen = [e for e in endpoints if e['tag'] == tag]
        assert len(chosen) == 1
        prices[model] = [str(Decimal(chosen[0]['pricing'][k]) * 1000000) for k in ['prompt', 'completion', 'input_cache_read']]
    expected_prices = [['0.07', '0.5', '0.008'], ['0.1', '0.5', '0.01'], ['4', '20', '0.2']]
    check('fixed providers, standard tier and per-million units', [[Decimal(v) for v in p] for p in prices.values()] ==
          [[Decimal(v) for v in p] for p in expected_prices], prices)
    token_values = [Decimal('20.5'), Decimal('6.74'), Decimal('8.04')]
    check('fixed rolling basket arithmetic (not independent weekly samples)', sum(token_values) == Decimal('35.28') and
          [round(v / sum(token_values)*100, 2) for v in token_values] == [Decimal('58.11'), Decimal('19.10'), Decimal('22.79')])
    check('WDC same-quarter cash bridge arithmetic', sum([1779,104,79,-30,3,-206,-269,52,-14,-83,131,58]) == 1604 and 1604-227 == 1377,
          'Arithmetic only; statement classification and period reviewed in source-findings, not independently attested.')
    steps = [data(f'priority-2026-10-24-step{i}-evidence') for i in range(1,5)]
    check('four workstreams retain explicit factual gaps', all(s['objectiveSatisfied'] is False for s in steps))
    c = steps[0]['childress']
    check('Childress original window, reported floor and unknown cash retained', c['eventDeadline'] == '2026-12-31 America/Chicago end-of-day' and
          c['evidenceDeadline'] == '2027-01-31 Asia/Shanghai end-of-day' and c['reportedAcceptedLowerBoundITMW'] == 50 and
          c['currentTotalAcceptedITMW'] is None and c['sameBatchCash'] is None and c['migrationScore'] is None)
    check('both product objects retain five missing economic fields', len(steps[1]['objects']) == 2 and
          all(len(o['fields']) == 5 and all(f['value'] is None for f in o['fields'].values()) for o in steps[1]['objects']))
    check('ERCOT two events are not falsely assigned sites or causes', [(e['dateLabel'],e['MWLossOfLCLs']) for e in steps[2]['events']] ==
          [('2026-09-20',155),('2026-09-23',137)] and all(e[k] is None for e in steps[2]['events'] for k in
          ['officialEventId','site','POIWaveform','controlFirmwareVersion','rootCause','remediation','sameConditionRetest']))

    changed_files = subprocess.check_output(['git','diff','--name-only',baseline['baseCommit']],cwd=ROOT,text=True).splitlines()
    new_files = subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
    markdown = sorted({p for p in changed_files+new_files if p.endswith('.md') and not p.startswith('sources/archive/')})
    broken = []
    for p in markdown:
        for target in re.findall(r'\]\(([^\s)]+)(?:\s+[^)]*)?\)',read(p)):
            if re.match(r'^[a-z]+:',target,re.I) or target.startswith(('#','/')): continue
            path = unquote(target.split('#')[0]).strip('<>')
            if path and not (ROOT / p).parent.joinpath(path).exists(): broken.append([p,target])
    check('local Markdown targets in changed research and review files exist',not broken,{'files':len(markdown),'broken':broken})
    report = {'date':'2026-10-24','baseCommit':baseline['baseCommit'],
              'scope':'Offline file integrity, record alignment, selected arithmetic and explicit unknown boundaries; not all external facts independently verified.',
              'checks':CHECKS,'passed':all(c['passed'] for c in CHECKS),'overallObjectiveSatisfied':False}
    (RESULTS/'priority-2026-10-24-research-acceptance.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'checks':len(CHECKS),'passed':report['passed'],'failures':[c for c in CHECKS if not c['passed']]},ensure_ascii=False))
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
