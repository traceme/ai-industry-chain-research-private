"""Merge P13 access attempts without treating a fetched page as verified research.

Run from any directory:
  python3 -I tasks/p13_sources.py --manifest /tmp/.../retry-manifest.json
The fetcher may still be running; a partial manifest is a progress snapshot only.
"""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'tasks' / 'results'


def write_json(path, value):
    staging = path.with_suffix(path.suffix + '.tmp')
    staging.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    staging.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', action='append', default=[])
    args = parser.parse_args()
    inventory_path = RESULTS / 'p13-scan-inventory.json'
    access_path = RESULTS / 'p13-source-access.json'
    inventory = json.loads(inventory_path.read_text())
    access = json.loads(access_path.read_text())
    items = inventory['items']
    assert len(items) == 307 and len({item['id'] for item in items}) == 307

    corrected = []
    for item in items:
        original = item['urls']
        cleaned = list(dict.fromkeys(re.split(r'[（；，]', url, maxsplit=1)[0] for url in original))
        if original != cleaned:
            item['rawUrls'] = list(dict.fromkeys(item.get('rawUrls', []) + original))
            item['urls'] = cleaned
            corrected.append({'id': item['id'], 'before': original, 'after': cleaned})

    sources = access['sources']
    identity = lambda row: (row['url'], row.get('backend'), row.get('sha256'), row.get('status'), row.get('error'))
    seen = {identity(row) for row in sources}
    added = 0
    for manifest in args.manifest:
        rows = json.loads(Path(manifest).read_text())
        if isinstance(rows, dict):
            rows = rows['sources']
        for row in rows:
            if identity(row) not in seen:
                sources.append(row)
                seen.add(identity(row))
                added += 1

    by_url = {}
    for row in sources:
        by_url.setdefault(row['url'], []).append(row)
    for item in items:
        # Do not overwrite review/current, or upgrade status based on HTTP success.
        item['sourceResults'] = [row for url in item['urls'] for row in by_url.get(url, [])]

    due_urls = {url for item in items if item['due'] for url in item['urls']}
    missing = sorted(due_urls - by_url.keys())
    counts = Counter(row['status'] for row in sources)
    access['note'] = '访问尝试审计，保留原错误链接及各轮失败；retrieved仅为正文候选，不能代替指标核验。抓取进程可仍在运行，本快照不证明全部入口已处理。'
    write_json(access_path, access)
    write_json(inventory_path, inventory)
    summary = {
        'asOf': inventory['asOf'], 'newAttemptsMerged': added,
        'attemptsByStatus': dict(counts), 'dueItems': sum(item['due'] for item in items),
        'dueUniqueUrls': len(due_urls), 'dueUrlsWithoutRecordedAttempt': missing,
        'urlCorrections': corrected,
        'manuallyReviewedItems': sum(item['review'] != '待核验' for item in items),
        'note': '人工复核数不是指标齐备数；指标仍可缺字段或仅有历史读数。'
    }
    write_json(RESULTS / 'p13-source-progress.json', summary)
    print(json.dumps({k: v for k, v in summary.items() if k not in ['dueUrlsWithoutRecordedAttempt', 'urlCorrections']}, ensure_ascii=False))
    print(f'Unattempted corrected URLs: {len(missing)}; corrected rows this run: {len(corrected)}')


if __name__ == '__main__':
    main()
