/** Build-level P2 contract. Run after Astro/Pagefind, independently of legacy check-dist.
 * Data wins: prefixed profiles explicitly choose local primaries; the targets view prefers US carriers.
 * Old check-dist still expects purity. P5 owns that migration; this test requires its absence.
 */
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const dist = process.argv[2] ? pathToFileURL(resolve(process.argv[2]) + '/') : new URL('../dist/', import.meta.url);
const page = readFileSync(new URL('targets/index.html', dist), 'utf8');
const cards = [...page.matchAll(/<article\b[^>]*data-target-card[\s\S]*?<\/article>/g)].map((m) => m[0]);
const visible = cards.filter((c) => !/^[^>]*\bhidden(?:[\s=>])/.test(c));
assert.ok(visible.length >= 90, `default cards ${visible.length}`);
for (const card of cards) assert.match(card, /href="\/c\/C\d+\/"/);
const tsm = cards.find((c) => /data-carrier="2330/.test(c));
assert.ok(tsm); assert.match(tsm, /data-primary="TSM"/); assert.match(tsm, /暂不交易/);
for (const card of cards.filter((c) => /(?:· OTC|data-carrier="[A-Z]{4}[YF]")/.test(c))) {
  if (!/准入已确认[（(]委托人\s+\d{4}-\d{2}-\d{2}[）)]/.test(card)) assert.doesNotMatch(card, /data-admission="已确认"/);
}
assert.doesNotMatch(page, /拿租者|观察窗|买入|卖出|加仓|减仓|目标价|入场|确信度|持仓/);
const companies = readdirSync(new URL('../../companies/', import.meta.url)).filter((f) => f.endsWith('.md'));
const routes = readdirSync(new URL('companies/', dist)).filter((slug) => existsSync(new URL(`companies/${slug}/index.html`, dist)));
assert.equal(routes.length, companies.length);
for (const file of companies) {
  const slug = file.slice(0, -3);
  assert.ok(routes.includes(slug));
  const html = readFileSync(new URL(`companies/${slug}/index.html`, dist), 'utf8');
  assert.match(html, /最近核验日/); assert.match(html, /关联卡点/); assert.match(html, /dossier-body/);
}
assert.equal(existsSync(new URL('purity/index.html', dist)), false);
assert.match(readFileSync(new URL('c/C16/index.html', dist), 'utf8'), /href="\/companies\/ASML\/"/);
const progress = readFileSync(new URL('progress/index.html', dist), 'utf8');
assert.doesNotMatch(progress, /<details[^>]*company-document/);
for (const slug of routes) assert.ok(progress.includes(`/companies/${slug}/`));
console.log(`P2 pages passed: default ${visible.length} / total ${cards.length}; company routes ${routes.length}.`);
