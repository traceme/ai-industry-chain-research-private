import { execFileSync } from 'node:child_process';
import { readFileSync, mkdirSync, copyFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { parseImageBrief } from '../src/lib/image-brief.ts';
const root = fileURLToPath(new URL('../../', import.meta.url));
for (const version of [3, 4, 5]) {
  if (!existsSync(join(root, `artifacts/ai-industry-brief-v${version}.zip`)) || !existsSync(join(root, `artifacts/ai-industry-brief-v${version}-mobile.zip`))) execFileSync('python3', [join(root, `artifacts/brief-images-v${version}/source/package.py`)]);
  const source = join(root, `artifacts/brief-images-v${version}`);
  const brief = parseImageBrief(readFileSync(join(source, 'source/manifest.json'), 'utf8'));
  if (!brief || brief.version !== version) throw new Error('图片清单尚未核验或版本不匹配');
  for (const page of brief.pages) {
    const from = join(source, page.image);
    if (createHash('sha256').update(readFileSync(from)).digest('hex') !== page.sha256) throw new Error(`图片版本不匹配: ${page.slug}`);
    const directory = join(root, `site/dist/brief-assets/v${version}`, page.mobile ? 'mobile' : 'images');
    mkdirSync(directory, { recursive: true });
    copyFileSync(from, join(directory, `${page.slug}.png`));
  }
  const packages = JSON.parse(readFileSync(join(source, 'source/package-checks.json'), 'utf8'));
  mkdirSync(join(root, 'site/dist/downloads'), { recursive: true });
  for (const name of [`ai-industry-brief-v${version}.zip`, `ai-industry-brief-v${version}-mobile.zip`]) {
    const from = join(root, 'artifacts', name);
    const expected = packages.find(p => p.path === name)?.sha256;
    if (createHash('sha256').update(readFileSync(from)).digest('hex') !== expected) throw new Error(`压缩包版本不匹配: ${name}`);
    copyFileSync(from, join(root, 'site/dist/downloads', name));
  }
  console.log(`图片V${version}：${brief.pages.length}张PNG与两份离线包已核验并发布。`);
}
