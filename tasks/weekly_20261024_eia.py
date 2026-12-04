"""Reproduce the October 24 EIA month comparison from archived original XLSX files.

Read-only source handling. Missing identifiers are excluded from joins, not
invented; missing capacities remain blank. No count change is called net power.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

from p13_eia860 import extract, summary

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'sources/archive/2026-10-24-scan'
EXPECTED = {
    'august': 'b4b70abb4c217e8e2658c3bde7608a3d530e86a81279ccc572ced82a200e9f1c',
    'september': 'bcef74e1af991680731aeecfda967f5950db4ce739bb584edd8b8774c7e6da17',
}
FIELDS = ['sheet', 'Status', 'Plant Name', 'Plant State', 'Prime Mover Code',
          'Energy Source Code', 'Nameplate Capacity (MW)', 'Net Summer Capacity (MW)',
          'Operating Month', 'Operating Year', 'Planned Operation Month',
          'Planned Operation Year']


def analyze():
    months, indices, raw = {}, {}, {}
    for month, expected in EXPECTED.items():
        path = ARCHIVE / f'eia-{month}.xlsx'
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'{month}: source changed; do not silently recompute history')
        rows, sheets = extract(path)
        keys = [(r['Plant ID'], r['Generator ID']) for r in rows if r.get('Plant ID', '').isdigit()]
        duplicates = [k for k, n in Counter(keys).items() if n > 1]
        if duplicates:
            raise ValueError(f'{month}: ambiguous cross-sheet keys: {duplicates}')
        assert len(sheets) == 7
        indices[month] = {(r['Plant ID'], r['Generator ID']): r for r in rows if r.get('Plant ID', '').isdigit()}
        raw[month] = rows
        months[month] = {
            'source': str(path.relative_to(ROOT)), 'sha256': actual,
            'records': len(rows), 'sheets': sheets,
            'byStatus': summary(rows, ['sheet', 'Status']),
            'missingPlantID': [{'sheet': r['sheet'], 'sourceRow': r['sourceRow'],
                                'plant': r['Plant Name'], 'generator': r['Generator ID']}
                               for r in rows if not r.get('Plant ID', '').isdigit()],
            'duplicateKeys': duplicates,
        }
    before, after = indices['august'], indices['september']
    changes = []
    for key in sorted(before.keys() | after.keys()):
        old, new = before.get(key, {}), after.get(key, {})
        if not any(r.get('Energy Source Code') == 'NG' and r.get('Prime Mover Code') in ['CT', 'GT', 'CA'] for r in [old, new]):
            continue
        changed = [field for field in FIELDS if old.get(field) != new.get(field)]
        if changed:
            changes.append({'key': list(key), 'changedFields': changed,
                            'before': old or None, 'after': new or None})
    entered = [r for r in changes if r['after'] and r['after'].get('Status', '').startswith('(OP)')
               and not (r['before'] or {}).get('Status', '').startswith('(OP)')]
    checks = {
        'augustRecords': len(raw['august']) == 40008,
        'septemberRecords': len(raw['september']) == 40149,
        'sevenSheetsEach': all(len(m['sheets']) == 7 for m in months.values()),
        'oldMissingIDsRemainUnmatched': len(months['august']['missingPlantID']) == 12,
        'onlyNGTargetEnteringOP': [r['key'] for r in entered] == [['165', '4']],
        'GRECActualMonth': after[('165', '4')]['Operating Month'] == '9',
        'GRECActualYear': after[('165', '4')]['Operating Year'] == '2026',
        'GRECNameplateMW': after[('165', '4')]['Nameplate Capacity (MW)'] == '594',
        'GRECSummerMW': after[('165', '4')]['Net Summer Capacity (MW)'] == '416',
    }
    assert all(checks.values()), checks
    return {'checkedAt': '2026-10-24', 'publishedAt': '2026-10-23',
            'sourceIndex': 'https://www.eia.gov/electricity/data/eia860m/index.php',
            'joinKey': ['Plant ID', 'Generator ID'], 'months': months,
            'gasScope': 'NG and CT/GT/CA in either month; not all fuels or engines',
            'gasChanges': changes, 'gasEnteredOP': entered,
            'limitations': ['初步统计可被追溯修订；记录增减不是净投运',
                           '八月12条缺Plant ID记录不以名称硬配九月，未补零',
                           'OP、夏季净容量均不证明AI客户接受、可靠供电或现金回款'],
            'checks': checks}


if __name__ == '__main__':
    result = analyze()
    target = ROOT / 'tasks/results/weekly-2026-10-24-eia.json'
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'records': {k: v['records'] for k, v in result['months'].items()},
                      'gasChanges': len(result['gasChanges']),
                      'enteredOP': [v['key'] for v in result['gasEnteredOP']],
                      'checks': result['checks']}, ensure_ascii=False))
