#!/usr/bin/env python3
"""Package each reading variant and verify every stored PNG against its source."""
import hashlib, json, zipfile
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, parse_qs
BASE = Path(__file__).resolve().parent.parent
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.paths = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src') and value:
                url = urlparse(value)
                if not url.scheme:
                    self.paths.append(url.path)
                    self.paths.extend(parse_qs(url.query).get('image', []))
packages = []
for mobile in [False, True]:
    kind = 'mobile' if mobile else 'boards'
    folder = 'mobile' if mobile else 'images'
    target = BASE.parent / ('ai-industry-brief-v5-mobile.zip' if mobile else 'ai-industry-brief-v5.zip')
    files = {p.relative_to(BASE).as_posix(): p for p in sorted((BASE / folder).glob('*.png'))}
    assert len(files) == (44 if mobile else 22)
    files['index.html'] = BASE / f'index-{kind}.html'
    for name in ['viewer.html', 'README.md', 'REVIEW.md', 'SOURCES.md', 'REPORT-MAP.md']:
        files[name] = BASE / name
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, source in files.items():
            info = zipfile.ZipInfo(name, (2026, 10, 27, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, source.read_bytes())
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
        for name, source in files.items():
            assert archive.read(name) == source.read_bytes(), name
        parser = Links(); parser.feed(archive.read('index.html').decode())
        assert all(p in archive.namelist() for p in parser.paths), parser.paths
    packages.append({'path': target.name, 'images': 44 if mobile else 22,
        'bytes': target.stat().st_size, 'sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
        'crc': 'passed', 'allMembersEqualSources': True, 'galleryLinks': 'passed'})
(BASE / 'source/package-checks.json').write_text(json.dumps(packages, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(packages, ensure_ascii=False, indent=2))
