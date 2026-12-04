#!/usr/bin/env python3
"""Package the versioned export; the reproducible ZIP is not tracked in Git."""
from pathlib import Path
import zipfile,hashlib,json
base=Path(__file__).resolve().parent.parent
archive=base.parent/'ai-industry-brief-v1.zip'
files=[p for p in sorted(base.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='.DS_Store']
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files: z.write(p,Path('brief-images-v1')/p.relative_to(base))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for p in files:
        assert z.read(str(Path('brief-images-v1')/p.relative_to(base)))==p.read_bytes()
    assert len([n for n in z.namelist() if '/images/' in n and n.endswith('.png')])==22
print(json.dumps({'archive':str(archive),'files':len(files),'bytes':archive.stat().st_size,'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'zipRoundTrip':'passed'},ensure_ascii=False))
