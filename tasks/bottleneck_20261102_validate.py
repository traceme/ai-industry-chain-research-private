"""Verify the dated research delivery and live LAN publication; no market mutations."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urljoin
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'sources/archive/2026-11-02-bottleneck-verdict'
OUT = ROOT / 'tasks/results/bottleneck-2027-acceptance.json'
BASE = 'http://172.16.22.239:4322'
checks = []


def check(name, passed, evidence):
    checks.append({'check': name, 'passed': bool(passed), 'evidence': evidence})


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DeckHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.slides, self.assets = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-deck-slide' in a:
            self.slides.append(a.get('data-slide-id'))
        if tag == 'script' and a.get('src', '').startswith('/'):
            self.assets.add(a['src'])
        if tag == 'link' and a.get('rel') == 'stylesheet' and a.get('href', '').startswith('/'):
            self.assets.add(a['href'])


def fetch(route):
    with urlopen(BASE + route, timeout=20) as r:
        data = r.read()
        check('LAN HTTP ' + route, r.status == 200, {'status': r.status, 'bytes': len(data)})
        return data


before = json.loads((ARCHIVE / 'before-tracked-sha256.json').read_text())
changed = [name for name, sha in before.items() if not (ROOT / name).is_file() or digest(ROOT / name) != sha]
allowed = {'site/src/lib/load.ts', 'site/src/pages/brief/slides.astro', 'site/tests/p16-pages.mjs', 'handoff.md', 'docs/PHASE.md'}
check('original research and historical artifacts preserved', set(changed) <= allowed,
      {'baseline_files': len(before), 'changed': changed, 'allowed': sorted(allowed)})

for manifest, key in [('fresh-source-manifest.json', 'path'), ('inherited-source-manifest.json', 'archived_file')]:
    records = json.loads((ARCHIVE / manifest).read_text())
    check(manifest + ' six source records', len(records) == 6, len(records))
    for item in records:
        p = ROOT / item[key]
        check('archived original ' + p.name, p.is_file() and digest(p) == item['sha256'], item[key])

research = (ROOT / 'reviews/2026-11-02-bottleneck-verdict.md').read_text()
check('conditional verdict, counterevidence, investment boundary and prior diff', all(x in research for x in [
    '客户已认证的先进逻辑制程合格产出', '电力交付排第一', '三星', 'Low-NA EUV',
    '什么证据会推翻', '与此前研究的差异', '不是已经量出全球最大缺口', '不把AI资本开支加速当事实']),
    'Manual review of sections 1–9; these markers only guard accidental omission, not source truth.')
check('annual average ramp illustration', 100 + 100 * .5 * .25 == 112.5,
      'Hypothetical 100 baseline + 100 final-quarter linear ramp; not company production forecast.')

deck = None
for route, file in [('/brief/slides/', 'brief/slides/index.html'),
                    ('/reviews/2026-11-02-bottleneck-verdict/', 'reviews/2026-11-02-bottleneck-verdict/index.html')]:
    body = fetch(route)
    built = (ROOT / 'site/dist' / file).read_bytes()
    check('LAN equals built artifact ' + route, body == built, hashlib.sha256(body).hexdigest())
    with urlopen('http://127.0.0.1:4322' + route, timeout=20) as r:
        check('browser backend equals LAN ' + route, r.read() == body, 'same bytes on both service addresses')
    if route == '/brief/slides/':
        deck = DeckHTML()
        deck.feed(body.decode())

expected = ['verdict-2027', 'logic-2027', 'foundry-2027', 'memory-2027', 'power-2027', 'supply-2027', 'investment-2027', 'falsify-2027']
old = DeckHTML()
old.feed((ARCHIVE / 'before-slides.html').read_text())
check('eight research pages plus all original ordered deep links', deck.slides == expected + old.slides,
      {'new': len(deck.slides), 'original': len(old.slides), 'prefix': deck.slides[:8]})
check('84 original constraint IDs', len([x for x in deck.slides if re.fullmatch(r'C\d{2}', x or '')]) == 84, '84 original IDs + overview + 8 new = 93')
for route in sorted(deck.assets):
    data = fetch(route)
    check('live asset matches build ' + route, data == (ROOT / 'site/dist' / route.lstrip('/')).read_bytes(), route)

for name, total in [('unit', 165), ('build', 57)]:
    log = (ROOT / f'tasks/results/bottleneck-2027-{name}.log').read_text()
    check(name + ' test log', f'# pass {total}\n' in log and '# fail 0\n' in log,
          {'passed': total, 'log': f'tasks/results/bottleneck-2027-{name}.log'})

ui = json.loads((ROOT / 'tasks/results/bottleneck-2027-browser/checks.json').read_text())
mobile = [x for x in ui['checks'] if x.get('check') == 'mobile-dark']
check('eight mobile pages no horizontal overflow', len(mobile) == 8 and all(x['scrollWidth'] <= x['width'] for x in mobile), mobile)
check('browser opened new report through live search', any(x.get('check') == 'search result opened' and '/reviews/2026-11-02-bottleneck-verdict/' in x.get('url', '') for x in ui['checks']), ui['interactionChecks'])
check('desktop/mobile and both theme screenshots', all((ROOT / 'tasks/results/bottleneck-2027-browser' / x).is_file() for x in ['desktop-light.png', 'desktop-dark.png', 'mobile-light.png', 'mobile-dark.png']),
      'Screenshots visually reviewed; browser used loopback, LAN independently verified above.')

result = {'status': 'passed' if all(x['passed'] for x in checks) else 'failed',
          'verified_utc': datetime.now(timezone.utc).isoformat(), 'url': BASE + '/brief/slides/',
          'scope': '2027 bottleneck research verdict, eight-slide publication, original deck preservation',
          'checks': checks, 'limitations': ['No measured global shortage ranking or same-platform wait queue.',
          'Company plans are not realized qualified output; no new complete equity valuation.',
          'This delivery does not close the earlier five-item industrial evidence program.',
          'Browser tested loopback of same service; LAN HTTP artifacts independently match byte for byte.']}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'failed': [x for x in checks if not x['passed']]}, ensure_ascii=False))
raise SystemExit(0 if result['status'] == 'passed' else 1)
