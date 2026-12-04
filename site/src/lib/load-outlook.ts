import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { KB_ROOT } from './load.ts';
import { parseOutlook } from './outlook.ts';
import { parseRevenueMechanisms } from './revenue.ts';
import { parseDocument } from './kb.ts';
export function loadOutlook(root = KB_ROOT) {
  const path = join(root, 'docs/RESEARCH-OUTLOOK.md');
  return parseOutlook(existsSync(path) ? readFileSync(path, 'utf8') : '');
}
export function loadCase(slug: string, root = KB_ROOT) {
  if (!/^[a-z0-9-]+$/.test(slug)) throw new Error('Invalid case slug');
  const path = `reviews/${slug}.md`;
  return parseDocument(readFileSync(join(root, path), 'utf8'), path);
}

export function loadRevenueMechanisms(root = KB_ROOT) {
  const path = join(root, 'docs/REVENUE-MECHANISMS.md');
  return parseRevenueMechanisms(existsSync(path) ? readFileSync(path, 'utf8') : '');
}
