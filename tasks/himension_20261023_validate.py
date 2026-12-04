"""Reconcile the fixed Himension 2026Q2 snapshot, without network or mutations."""

from collections import Counter
from pathlib import Path
import hashlib
import json
import math
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'sources/archive/2026-10-23-himension-2026q2'
DATA = ROOT / 'tasks/results/himension-2026-10-23-holdings.json'
REPORT = ROOT / 'reviews/2026-10-23-himension-holdings-bottleneck-map.md'


def main():
    data = json.loads(DATA.read_text())
    rows = data['holdings']
    ns = {'f': 'http://www.sec.gov/edgar/document/thirteenf/informationtable'}
    xml = ET.parse(ARCHIVE / 'information-table.xml').getroot()
    entries = xml.findall('f:infoTable', ns)
    assert len(entries) == len(rows) == data['entry_count'] == 168
    assert len({r['cusip'] for r in rows}) == len({r['ticker'] for r in rows}) == 168
    fields = {
        'name': 'f:nameOfIssuer',
        'share_class': 'f:titleOfClass',
        'cusip': 'f:cusip',
        'value_usd': 'f:value',
        'shares': 'f:shrsOrPrnAmt/f:sshPrnamt',
        'share_type': 'f:shrsOrPrnAmt/f:sshPrnamtType',
        'put_call': 'f:putCall',
    }
    report = REPORT.read_text()
    full_table = report.split('## 3. 全量168项：逐项卡点映射', 1)[1].split('## 4.', 1)[0]
    for i, (entry, row) in enumerate(zip(entries, rows), 1):
        assert row['row'] == i
        for field, xpath in fields.items():
            actual = entry.findtext(xpath, default='', namespaces=ns)
            expected = int(actual) if field in ('shares', 'value_usd') else actual
            assert row[field] == expected, (i, field, row[field], expected)
        assert row['primary_mapping'] and row['boundary'] and row['role']
        assert math.isclose(row['weight_pct'], row['value_usd'] / data['total_value_usd'] * 100)
        assert full_table.count(f'| **{row["ticker"]}** · ') == 1, row['ticker']
        line = next(line for line in full_table.splitlines() if line.startswith(f'| **{row["ticker"]}** · '))
        assert f'| {row["shares"]:,} | {row["value_usd"]:,} | {row["weight_pct"]:.3f}% |' in line
    total = sum(r['value_usd'] for r in rows)
    cover = (ARCHIVE / 'cover-via-jina.txt').read_text()
    assert total == data['total_value_usd'] == 1_630_355_272
    assert re.search(r'Entry Total:\s*168', cover)
    assert re.search(r'Value Total:\s*1,630,355,272', cover)
    assert math.isclose(sum(r['weight_pct'] for r in rows), 100.0)
    assert Counter(r['security_type'] for r in rows) == {'股票/ADR': 162, 'ETF': 6}
    assert {r['ticker'] for r in rows if r['security_type'] == 'ETF'} == {'ARKG', 'EWZ', 'EWW', 'EIDO', 'USD', 'VNM'}
    assert all(r['share_type'] == 'SH' and not r['put_call'] for r in rows)
    members = []
    for group in data['groups']:
        part = [r for r in rows if r['group_id'] == group['id']]
        assert len(part) == group['count']
        assert sum(r['value_usd'] for r in part) == group['value_usd']
        assert set(group['tickers']) == {r['ticker'] for r in part}
        members.extend(group['tickers'])
    assert Counter(members) == Counter(r['ticker'] for r in rows)
    for item in json.loads((ARCHIVE / 'provenance.json').read_text())['artifacts']:
        assert hashlib.sha256((ARCHIVE / item['path']).read_bytes()).hexdigest() == item['sha256']
    # Resolve every repository Markdown link, including CID links and unnumbered research.
    for link in re.findall(r'\]\(([^)]+)\)', report):
        if link.startswith(('https://', 'http://', '#')):
            continue
        assert (REPORT.parent / link.split('#')[0]).resolve().is_file(), link
    print(json.dumps({
        'status': 'PASS', 'entries': 168, 'stocks_or_adrs': 162, 'etfs': 6,
        'total_value_usd': total, 'xml_fields_reconciled': len(rows) * len(fields),
        'full_report_rows': len(rows), 'groups': len(data['groups']),
        'weight_sum_pct': round(sum(r['weight_pct'] for r in rows), 10),
        'scope': '核对完整性、原值、分组与文件；不把机械验证当作经济租实证审核',
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
