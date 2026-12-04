import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { parseKnowledgeBase, parseDocument, type Snapshot } from './kb.ts';
import { parseImageBrief } from './image-brief.ts';

declare const __KB_ROOT__: string;
export const KB_ROOT = typeof __KB_ROOT__ === 'string' ? __KB_ROOT__ : fileURLToPath(new URL('../../../', import.meta.url));
/** The only filesystem boundary. Optional directories may be absent or empty.
 * docs includes MARKETS/GLOSSARY; reviews includes _candidates; company texts are read once.
 */
export function readSnapshot(root = KB_ROOT): Snapshot {
  const files: Snapshot = {};
  for (const dir of ['constraints', 'map', 'reviews', 'signals', 'companies', 'docs', 'tasks/results']) {
    if (!existsSync(join(root, dir))) continue;
    for (const name of readdirSync(join(root, dir)).sort()) {
      if (!name.endsWith('.md')) continue;
      try { files[`${dir}/${name}`] = readFileSync(join(root, dir, name), 'utf8'); }
      catch { console.warn(`[T8] 无法读取 ${dir}/${name}，已忽略`); }
    }
  }
  if (existsSync(join(root, 'watchlist.md'))) files['watchlist.md'] = readFileSync(join(root, 'watchlist.md'), 'utf8');
  if (existsSync(join(root, 'tasks/jobs.json'))) files['tasks/jobs.json'] = readFileSync(join(root, 'tasks/jobs.json'), 'utf8');
  if (existsSync(join(root, 'tasks/review-index.md'))) files['tasks/review-index.md'] = readFileSync(join(root, 'tasks/review-index.md'), 'utf8');
  return files;
}
export function loadKnowledgeBase(root = KB_ROOT) { return parseKnowledgeBase(readSnapshot(root)); }
export function loadImageBrief(root = KB_ROOT, version: 3 | 4 | 5 = 5) {
  const path = join(root, `artifacts/brief-images-v${version}/source/manifest.json`);
  const brief = existsSync(path) ? parseImageBrief(readFileSync(path, 'utf8')) : null;
  if (!brief || brief.version !== version) throw new Error('图片清单缺失或未通过尺寸、哈希与版本配对核验；先完成图卡渲染。');
  return brief;
}

export function loadBottleneckBrief(root = KB_ROOT) {
  const source = 'docs/2026-11-02-bottleneck-brief.md';
  return parseDocument(readFileSync(join(root, source), 'utf8'), source);
}
