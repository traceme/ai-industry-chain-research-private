"""Verify the eight scoped revisions and their versioned audit trail, offline."""

from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
IDS = {'C07', 'C28', 'C32', 'C37', 'C44', 'C46', 'C58', 'C61'}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def section(text, name):
    return text.split('## ' + name, 1)[1].split('\n## ', 1)[0]


def field(text, name):
    return re.search(r'^\| ' + re.escape(name) + r' \| (.*?) \|$', text, re.M)[1]


def main():
    previous_path = 'tasks/results/current-audit-2026-10-23.json'
    previous = json.loads((ROOT / previous_path).read_text())
    current = json.loads((ROOT / 'tasks/results/current-audit-2026-10-24.json').read_text())
    evidence = json.loads((ROOT / 'tasks/results/dossier-revisions-2026-10-24-evidence.json').read_text())
    base = evidence['baseCommit']

    def git_bytes(path):
        return subprocess.check_output(['git', 'show', f'{base}:{path}'], cwd=ROOT)

    assert (ROOT / previous_path).read_bytes() == git_bytes(previous_path)
    old = {r['id']: r for r in previous['records']}
    now = {r['id']: r for r in current['records']}
    assert set(old) == set(now) and len(now) == 26
    assert current['revisionRequired'] == 0 and current['revisionsClosed'] == 8
    assert current['currentUnqualifiedPass'] == 0
    index = (ROOT / 'tasks/review-index.md').read_text()
    parsed_rows = {}
    for line in index.splitlines():
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) == 6 and re.fullmatch(r'[a-f0-9]{64}', cells[3]):
            assert cells[0] not in parsed_rows
            parsed_rows[cells[0]] = cells
    assert set(parsed_rows) == set(now)
    texts = {}
    for cid, item in now.items():
        before = old[cid]
        assert sha(item['dossier']) == item['sha256'], cid
        review = (ROOT / item['review']).read_text()
        assert item['sha256'] in review and '结论：' + item['verdict'] in review
        assert parsed_rows[cid][1:4] == [item['review'], item['date'], item['sha256']]
        assert before['missingEvidence'] == item['missingEvidence']
        assert (ROOT / before['review']).read_bytes() == git_bytes(before['review'])
        if cid not in IDS:
            assert item == before
            continue
        assert item['date'] == '2026-10-24' and item['reviewVersion'] == 2
        assert item['revisionRequired'] is None and item['resolvedRevision'] == before['revisionRequired']
        assert item['previousSha256'] == before['sha256']
        assert item['sha256'] != before['sha256'] and '整改项已通过' in item['verdict']
        assert len(item['resolutionChecks']) == 2
        assert all(c['result'] == '整改项通过' for c in item['resolutionChecks'])
        text = (ROOT / item['dossier']).read_text()
        texts[cid] = text
        earlier = git_bytes(item['dossier']).decode()
        assert hashlib.sha256(earlier.encode()).hexdigest() == before['sha256']
        stage = lambda t: re.match(r'S\d(?:\s*(?:到|–|—|-)\s*S\d)?', field(t, '阶段'))[0]
        assert stage(text) == stage(earlier), cid
        for name in ['供需状态', '优势状态', '对象属性', '定价与证据状态']:
            assert field(text, name) == field(earlier, name), (cid, name)
        # Moving the C28 rows must preserve the exact carrier/admission cells.
        access = lambda t: sorted(line.strip().strip('|').split('|')[-1].strip() for line in t.splitlines() if line.startswith('|') and '载体：' in line)
        assert access(text) == access(earlier), cid
        assert '- 2026-10-24：' in section(text, '变更日志')
        width = None
        for line in text.splitlines():
            if line.startswith('|'):
                n = len(line.strip().strip('|').split('|'))
                if width is None:
                    width = n
                assert n == width, (cid, 'table columns', line[:80])
            else:
                width = None

    assert '当前 P' in texts['C07'] and '历史代码 PSTG' in texts['C07']
    assert '2026-04-17' in texts['C07'] and '2026-08-26财报已使用NYSE: P' in texts['C07']
    assert '20250930-1.html，2025-09-30' not in texts['C07']
    assert '正文联合公告日期却明确为2025-09-29' in texts['C07']
    assert '| Comet |' not in section(texts['C28'], '谁拿租')
    assert '| ASM International |' not in section(texts['C28'], '谁拿租')
    assert '| VAT Group |' in section(texts['C28'], '谁拿租')
    assert all(name in section(texts['C28'], '相邻环节观察') for name in ['| Comet |', '| ASM International |'])
    assert '阶段证据重新审核候选' in texts['C32'] and '非本轮确认' in texts['C32']
    assert 'S3 表示合同、客户采用与扩产进入集中验证期' not in texts['C32']
    assert '历史假设；证据待复审' in texts['C37'] and '不是独立供需、估值重估或经济租实证' in texts['C37']
    wolf_row = next(l for l in texts['C44'].splitlines() if l.startswith('| Wolfspeed'))
    assert wolf_row.count('非独立：发行人') == 2 and '，独立）' not in wolf_row
    assert '验证台股直接投资渠道' not in section(texts['C46'], '投资结论')
    assert 'ADR载体仍未核实' in texts['C46']
    assert '原表台达准入仍写待核' not in texts['C58']
    assert '台股直接投资通道另核实' not in texts['C58']
    mechanism = section(texts['C61'], '机制')
    assert '到2026年产量较2024年增加超过120%' in mechanism
    assert all(word not in mechanism for word in ['在本年', '相对前年', '上一年发布'])
    assert '不是2026年已实现产量' in mechanism

    # Protect the previously fixed observation windows, admission policy and models.
    unchanged = ['AGENTS.md', 'RESEARCH-CHARTER.md', 'docs/MARKETS.md',
                 'signals/_scan-list.md', 'signals/_focus-cards.md',
                 'signals/2026-10-22-mh02-childress-baseline.md', 'docs/BRIEF.md']
    tracked = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', base], cwd=ROOT, text=True).splitlines()
    unchanged += [p for p in tracked if 'p14' in p.lower() and (ROOT / p).is_file()]
    for path in set(unchanged):
        assert (ROOT / path).read_bytes() == git_bytes(path), path
    print(json.dumps({'status': 'PASS', 'revised': sorted(IDS), 'reviewed_items_closed': 16,
                      'latest_hashes_match': 26, 'carried_forward_unchanged': 18,
                      'previous_reviews_unchanged': 26, 'unqualified_pass': 0,
                      'stage_codes_supply_advantage_and_admission_preserved': True,
                      'protected_files': len(set(unchanged)),
                      'scope': '机械与版本验收；业务推理见逐份v2意见及定向原件记录'},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
