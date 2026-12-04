import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { parse } from 'parse5';
import { targetUiCheck } from './target-ui-check.mjs';
import { parseRegister } from '../src/lib/kb.ts';

const site = resolve(dirname(fileURLToPath(import.meta.url)), '..');
export const FORBIDDEN = ['买入', '卖出', '加仓', '减仓', '目标价', '入场', '确信度', '胜率', '赔率', '概率', '涨幅', '收益率', '数倍股', '持仓', '仓位', '已完成', '进行中', '正在兴起', '机构入场', '消化涨幅', '最佳时机'];
export const INTERNAL = ['拿租者', '观察窗', '回溯推断'];
export const attr = (node, key) => node?.attrs?.find((a) => a.name === key)?.value;
export const all = (node, fn) => node ? [...(fn(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, fn))] : [];
export const text = (node) => !node || ['script', 'style'].includes(node.tagName) ? '' : node.value ?? (node.childNodes ?? []).map(text).join('');
const tagged = (node, key) => all(node, (n) => attr(n, key) !== undefined);
const first = (node, key, value) => all(node, (n) => attr(n, key) === value)[0];
const classes = (node, name) => all(node, (n) => (attr(n, 'class') ?? '').split(/\s+/).includes(name));
function markdownFiles(root, dir) {
  const path = join(root, dir);
  return existsSync(path) ? readdirSync(path).filter((name) => name.endsWith('.md') && statSync(join(path, name)).isFile()) : [];
}
/** Source discovery is independent of the website parser. Redirects are not content pages. */
export function expectedPages(root) {
  const pages = new Set(['index.html', ...['atlas', 'compare', 'compare/us', 'changes', 'evidence', 'research/logic', 'research/ecosystem', 'research/delivery', 'framework', 'targets', 'rotation', 'ledger', 'progress', 'panel', 'timeline', 'brief', 'brief/slides', 'brief/images', 'brief/images/v3', 'brief/images/v4', 'search', 'reviews'].map((route) => `${route}/index.html`)]);
  for (const version of [3, 4, 5]) {
    const imageManifest = join(root, `artifacts/brief-images-v${version}/source/manifest.json`);
    if (existsSync(imageManifest)) for (const page of JSON.parse(readFileSync(imageManifest, 'utf8')).pages) pages.add(`brief/images/${page.slug}/index.html`);
  }
  const registerPath = join(root, 'constraints/_register.md');
  const register = existsSync(registerPath) ? readFileSync(registerPath, 'utf8') : '';
  for (const match of register.matchAll(/^\|\s*(C\d+)\s*\|/gm)) pages.add(`c/${match[1]}/index.html`);
  for (const name of markdownFiles(root, 'constraints')) {
    const id = name.match(/^(C\d+)/)?.[1];
    if (id) pages.add(`c/${id}/index.html`);
  }
  for (const dir of ['map', 'reviews', 'signals', 'companies']) {
    for (const name of markdownFiles(root, dir)) pages.add(`${dir}/${name.slice(0, -3)}/index.html`);
  }
  return [...pages].sort();
}
function htmlFiles(dir, prefix = '') {
  return !existsSync(dir) ? [] : readdirSync(dir, { withFileTypes: true }).flatMap((entry) => entry.isDirectory()
    ? htmlFiles(join(dir, entry.name), `${prefix}${entry.name}/`) : entry.name.endsWith('.html') ? [`${prefix}${entry.name}`] : []);
}
export function scanWords(html, route) {
  const document = parse(html);
  function scan(node) {
    // ONLY allowlist: full research bodies on these document routes, preserving
    // historical records and quotations verbatim for audit. Headers/TOCs/sidebars,
    // list pages, glossaries, risk notes and disclaimers have no exemption.
    if (/^\/(reviews|signals|c|map|companies|research)\/[^/]+\/$/.test(route) && attr(node, 'data-research-body') !== undefined) return '';
    // Executable code, styles, URLs and machine data are not user-facing wording.
    if (['script', 'style'].includes(node.tagName)) return '';
    const labels = (node.attrs ?? []).filter((a) => ['title', 'aria-label', 'alt', 'placeholder'].includes(a.name)
      || (node.tagName === 'meta' && a.name === 'content')).map((a) => a.value).join(' ');
    return `${labels ? labels + ' ' : ''}${node.nodeName === '#text' ? node.value : (node.childNodes ?? []).map(scan).join('')}`;
  }
  const content = scan(document);
  return { forbidden: FORBIDDEN.filter((word) => content.includes(word)), internal: INTERNAL.filter((word) => content.includes(word)) };
}
export function checkDist(root = resolve(site, '..'), dist = join(site, 'dist')) {
  const expected = expectedPages(root), files = htmlFiles(dist);
  const missing = expected.filter((page) => !existsSync(join(dist, page)) || !statSync(join(dist, page)).isFile());
  const missingAssets = ['pagefind-ui.js', 'pagefind-ui.css', 'pagefind.js', 'pagefind-entry.json'].filter((name) => !existsSync(join(dist, 'pagefind', name)));
  const errors = [], violations = [], internal = [], documents = new Map();
  for (const file of files) {
    const html = readFileSync(join(dist, file), 'utf8'), route = '/' + file.replace(/index\.html$/, '');
    documents.set(file, parse(html));
    const scan = scanWords(html, route);
    violations.push(...scan.forbidden.map((word) => `${route}: ${word}`));
    internal.push(...scan.internal.map((word) => `${route}: ${word}`));
  }
  for (const legacy of ['purity', 'migration']) if (existsSync(join(dist, legacy, 'index.html'))) errors.push(`旧内容页仍存在：${legacy}`);
  const home = documents.get('atlas/index.html'), rotation = documents.get('rotation/index.html'), brief = documents.get('brief/index.html'), targets = documents.get('targets/index.html');
  const number = (node) => node && /^\d+$/.test(text(node).trim()) ? Number(text(node)) : NaN;
  const homeCount = number(all(first(home, 'data-map-kpi', 'current'), (n) => n.tagName === 'strong')[0]);
  const cardCounts = ['共识顶', '确认中'].map((label) => number(tagged(first(rotation, 'data-rotation-card', label), 'data-member-count')[0]));
  // Stage counts remain a view of historical research labels. The industry brief
  // instead covers all registered entries and must not imply confirmed shortages.
  const current = [homeCount, cardCounts.reduce((a, b) => a + b, 0)];
  if (!current.every(Number.isFinite) || new Set(current).size !== 1) errors.push(`首页与轮动标签计数不一致：${current.join('/')}`);
  const registerPath = join(root, 'constraints/_register.md');
  const register = parseRegister(existsSync(registerPath) ? readFileSync(registerPath, 'utf8') : '');
  const inventoryIds = tagged(first(brief, 'data-brief-table', 'inventory'), 'data-brief-id').map(n => attr(n, 'data-brief-id'));
  if (JSON.stringify([...inventoryIds].sort()) !== JSON.stringify(register.map(e => e.id).sort())) errors.push('产业汇报附录与登记表覆盖不一致');
  if (number(tagged(rotation, 'data-rotation-current')[0]) !== current[1]) errors.push('轮动总数与两卡计数不一致');
  for (const label of ['共识顶', '确认中']) {
    const card = first(rotation, 'data-rotation-card', label);
    if (tagged(card, 'data-rotation-member').length !== number(tagged(card, 'data-member-count')[0])) errors.push(`${label}成员数与标注计数不一致`);
  }
  const corpus = ['map', 'constraints'].flatMap((dir) => markdownFiles(root, dir).map((file) => ({ file: `${dir}/${file}`, body: readFileSync(join(root, dir, file), 'utf8') })));
  // Deterministic sample: five explanations + five next-stop quotes, never selected by matching success.
  const seenQuotes = new Set();
  const nextQuotes = tagged(rotation, 'data-source-quote').filter((node) => {
    const quote = text(node).trim(), key = `${attr(node, 'data-source-file')}:${quote}`;
    if (!quote || ['未填', '未知'].includes(quote) || seenQuotes.has(key)) return false;
    seenQuotes.add(key); return true;
  });
  const samples = [
    ...tagged(home, 'data-why').filter((n) => !['未填', '未知'].includes(text(n).trim())).slice(0, 5).map((node) => ({ node, kind: '首页一句话' })),
    ...nextQuotes.slice(0, 5).map((node) => ({ node, kind: '轮动下一站' })),
  ];
  const quotes = samples.map(({ node, kind }) => {
    const quote = text(node).trim(), source = attr(node, 'data-source-file');
    const match = corpus.find((item) => (!source || item.file === source) && item.body.includes(quote));
    if (!match) errors.push(`${kind}无逐字来源：${quote}`);
    return { kind, quote, source: match?.file ?? null };
  });
  if (samples.length !== 10) errors.push(`逐字抽查不足 10 条：${samples.length}`);
  const desktop = ['全局判断', '机会比较', '变化追踪', '证据下钻'], mobile = ['全局判断', '机会比较', '变化追踪', '证据下钻', '搜索'];
  for (const [file, doc] of documents) for (const [name, labels] of [['desktop-nav', desktop], ['tabbar', mobile]]) {
    const actual = all(classes(doc, name)[0], (n) => n.tagName === 'a').map(text);
    if (JSON.stringify(actual) !== JSON.stringify(labels)) errors.push(`${file} ${name} 顺序错误`);
  }
  for (const [name, doc] of [['首页', home], ['标的', targets], ['轮动', rotation]]) if (classes(doc, 'glossary').length !== 1) errors.push(`${name}术语行缺失`);
  for (const [name, doc] of [['首页', home], ['标的', targets], ['汇报', brief]]) if (tagged(doc, 'data-risk-notes').length !== 1) errors.push(`${name}风险块缺失`);
  const links = { anchors: 0, segments: 0, companies: 0 }, ids = new Set(tagged(targets, 'id').map((n) => attr(n, 'id')));
  if (ids.size !== tagged(targets, 'id').length) errors.push('标的页存在重复锚点');
  let rows = [];
  try { rows = JSON.parse(first(targets, 'id', 'target-data')?.childNodes?.map((n) => n.value ?? '').join('') || '[]'); } catch { errors.push('标的筛选数据非法'); }
  let runTargetUi;
  try { if (targets) runTargetUi = targetUiCheck(targets, dist); } catch (error) { errors.push(error.message); }
  for (const anchor of all(home, (n) => n.tagName === 'a')) {
    const href = attr(anchor, 'href') ?? '';
    if (href.startsWith('/targets/#')) {
      links.anchors++;
      if (!ids.has(decodeURIComponent(href.split('#')[1]))) errors.push(`标的锚点不存在：${href}`);
    }
    if (href.startsWith('/targets/?segment=')) {
      links.segments++;
      const segment = new URL(href, 'http://localhost').searchParams.get('segment');
      const select = first(targets, 'data-filter', 'segment');
      if (!all(select, (n) => n.tagName === 'option' && attr(n, 'value') === segment).length) errors.push(`环节选项不存在：${segment}`);
      const expected = rows.filter((row) => row.markets.includes('美国') && !row.registerOnly && row.segments.includes(segment)).map((row) => row.key);
      if (runTargetUi) {
        try {
          const result = runTargetUi(`?segment=${segment}`);
          if (result.segment !== segment || result.count !== expected.length || JSON.stringify(result.keys) !== JSON.stringify(expected)) errors.push(`实际脚本环节参数未生效：${segment}`);
        } catch (error) { errors.push(`实际脚本 ${segment}：${error.message}`); }
      }
    }
  }
  for (const [file, doc] of documents) for (const anchor of all(doc, (n) => n.tagName === 'a')) {
    const href = attr(anchor, 'href') ?? '';
    if (!href.startsWith('/companies/')) continue;
    if (file.startsWith('c/')) links.companies++;
    const pathname = decodeURIComponent(new URL(href, 'http://localhost').pathname);
    if (!documents.has(`${pathname.slice(1)}index.html`)) errors.push(`公司路由不存在：${file} → ${href}`);
  }
  return { expected: expected.length, pages: files.length, missing, missingAssets, violations, internal, current, quotes, links, errors };
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const result = checkDist(process.argv[2] ? resolve(process.argv[2]) : undefined, process.argv[3] ? resolve(process.argv[3]) : undefined);
  const failures = [...result.missing, ...result.missingAssets.map((a) => `pagefind/${a}`), ...result.violations, ...result.internal, ...result.errors];
  console.log(`check-dist：页面 ${result.pages}/${result.expected}；禁词 ${result.violations.length}；内部术语 ${result.internal.length}；当前 ${result.current.join('/')}；逐字来源 ${result.quotes.filter((q) => q.source).length}/10；链接 ${JSON.stringify(result.links)}；导航/术语/风险 ${result.errors.length ? '检查有失败' : '通过'}。`);
  if (failures.length) { console.error('check-dist 失败：\n' + failures.join('\n')); process.exitCode = 1; }
}
