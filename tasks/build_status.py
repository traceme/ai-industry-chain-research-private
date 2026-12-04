#!/usr/bin/env python3
"""生成 constraints/_status.md：登记表 → 档案的索引，含档案阶段、持久性、级别、审核状态。每次复盘后重跑。"""
import re, pathlib, datetime, hashlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
reg = (ROOT/'constraints/_register.md').read_text(encoding='utf-8')
rows = {}
seg = ''
for l in reg.splitlines():
    if l.startswith('## '): seg = l[3:].strip()
    m = re.match(r'^\| (C\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| ([ABCD]) \|', l)
    if m: rows[m.group(1)] = dict(name=m.group(2), typ=m.group(3), hyp=m.group(4), tier=m.group(6), seg=seg)
files = {f.stem.split('-')[0]: f for f in (ROOT/'constraints').glob('C*.md')}
reviews = {f.stem.split('.')[0]: f for f in (ROOT/'tasks/results').glob('C*.review.md')}
audit_index = ROOT/'tasks/review-index.md'
current_reviews = {}
if audit_index.exists():
    for line in audit_index.read_text(encoding='utf-8').splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 6 and re.fullmatch(r'C\d+', cells[0]) and re.fullmatch(r'[a-f0-9]{64}', cells[3]):
            cid, path, date, digest, scope, result = cells
            candidate = ROOT/path
            if re.fullmatch(r'tasks/results/[^/]+\.review\.md', path) and '..' not in path and candidate.is_file() and cid in files:
                body = candidate.read_text(encoding='utf-8')
                conclusion = re.search(r'^结论[：:]\s*(.+)', body, re.M)
                if re.search(rf'\b{cid}\b', body) and digest in body and conclusion:
                    matched = hashlib.sha256(files[cid].read_bytes()).hexdigest() == digest
                    current_reviews[cid] = (path, conclusion.group(1), matched)
            continue
        if len(cells) != 6 or not re.fullmatch(r'C\d+', cells[0]):
            continue
        cid, path = cells[:2]
        if not re.fullmatch(r'tasks/results/[^/]+\.review\.md', path) or '..' in path:
            continue
        candidate = ROOT/path
        if not candidate.is_file():
            continue
        body = candidate.read_text(encoding='utf-8')
        if re.search(rf'\b{cid}\b', body) and re.search(r'^结论[：:]', body, re.M):
            reviews.setdefault(cid, candidate)
out = [f"# 约束台账状态索引", "", f"生成：{datetime.date.today().isoformat()}。由 tasks/build_status.py 从登记表与档案自动生成；阶段取档案「阶段」字段首段，登记表假设阶段并列以显示偏差。", "",
       "| ID | 卡点 | 环节 | 级别 | 登记假设 | 档案阶段 | 持久性 | 档案 | 审核 |", "|---|---|---|---|---|---|---|---|---|"]
stage_count = {}
for cid in sorted(rows):
    r = rows[cid]; f = files.get(cid)
    stage = dur = '—'; link = '未建档'
    if f:
        t = f.read_text(encoding='utf-8')
        m = re.search(r'\| 阶段 \| (.*?) \|', t)
        if m:
            s = re.sub(r'【[^】]*】|\*\*', '', m.group(1))
            m2 = re.match(r'\s*(S\d(?:\s*(?:到|–|—|-)\s*S\d)?[^（；，。:：]*)', s)
            stage = (m2.group(1) if m2 else s[:20]).strip()[:18]
        m = re.search(r'\| 持久性评分 \|[^|]*?(\d)/5', t)
        dur = m.group(1) if m else '—'
        link = f"[{f.name}]({f.name})"
        key = re.match(r'S\d', stage); key = key.group(0) if key else '待定'
        stage_count[key] = stage_count.get(key, 0) + 1
    rv = reviews.get(cid)
    verdict = '—'
    if rv:
        vt = rv.read_text(encoding='utf-8')
        conclusion = re.search(r'^结论[：:]\s*(.+)', vt, re.M)
        result = conclusion.group(1) if conclusion else ''
        label = '通过' if result.startswith('通过') else ('退回' if result.startswith('退回') else '见意见')
        verdict = f'原审：[{label}](../{rv.relative_to(ROOT).as_posix()})（仅原版本，范围见审核索引）'
    elif f:
        verdict = '待补原审（执行摘要不作通过）'
    if cid in current_reviews:
        path, result, matched = current_reviews[cid]
        verdict += f'；本次补审：[{result}](../{path})（' + ('当前哈希匹配' if matched else '版本已变，须复核') + '）'
    out.append(f"| {cid} | {r['name']} | {r['seg'][:14]} | {r['tier']} | {r['hyp']} | {stage} | {dur} | {link} | {verdict} |")
out += ["", "审核来源与适用范围见 [审核索引](../tasks/review-index.md)；原审不覆盖其后修订。", "", "## 档案阶段计数", ""] + [f"- {k}：{v}" for k, v in sorted(stage_count.items())]
(ROOT/'constraints/_status.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out[-8:]))
