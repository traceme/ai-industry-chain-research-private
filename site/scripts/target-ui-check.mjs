// Execute the shipped target-page script against its generated controls/data.
// This checks URL hydration without a browser or network; it is not visual QA.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { runInNewContext } from 'node:vm';

const attr = (node, key) => node?.attrs?.find((a) => a.name === key)?.value;
const all = (node, fn) => node ? [...(fn(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((n) => all(n, fn))] : [];
export function targetUiCheck(doc, dist) {
  const nodes = all(doc, (n) => Boolean(n.tagName));
  const module = nodes.filter((n) => n.tagName === 'script' && attr(n, 'src'))
    .map((n) => readFileSync(join(dist, attr(n, 'src')), 'utf8')).find((script) => script.includes('target-data'));
  if (!module) throw new Error('标的页实际脚本缺失');
  return (search = '', hash = '') => {
    let scrolled = null;
    const wrappers = new Map();
    const wrap = (node) => {
      if (!node) return null;
      if (wrappers.has(node)) return wrappers.get(node);
      const result = {
        id: attr(node, 'id'), value: attr(node, 'value') ?? '', hidden: attr(node, 'hidden') !== undefined,
        checked: attr(node, 'checked') !== undefined,
        dataset: Object.fromEntries((node.attrs ?? []).filter((a) => a.name.startsWith('data-')).map((a) => [a.name.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase()), a.value])),
        textContent: (node.childNodes ?? []).map((n) => n.value ?? '').join(''), events: {},
        addEventListener(event, fn) { this.events[event] = fn; }, setAttribute() {},
        scrollIntoView() { scrolled = this.dataset.key; },
        closest() { let parent = node; while (parent && attr(parent, 'data-target-card') === undefined) parent = parent.parentNode; return wrap(parent); },
        querySelector() { return all(node, (n) => attr(n, 'data-matrix-company') !== undefined).map(wrap).find((n) => !n.hidden); },
      };
      wrappers.set(node, result);
      if (node.tagName === 'select') {
        result.options = all(node, (n) => n.tagName === 'option').map(wrap);
        result.value = attr(all(node, (n) => n.tagName === 'option' && attr(n, 'selected') !== undefined)[0], 'value') ?? '';
      }
      return result;
    };
    const tagged = (key) => nodes.filter((n) => attr(n, key) !== undefined).map(wrap);
    const cards = tagged('data-target-card');
    const selections = {
      '[data-filter]': tagged('data-filter'),
      '[data-target-theme]': tagged('data-target-theme'),
      '[data-target-card], [data-target-row], [data-matrix-company]': [...cards, ...tagged('data-target-row'), ...tagged('data-matrix-company')],
      '[data-market-row]': tagged('data-market-row'),
      'th[data-column]': nodes.filter((n) => n.tagName === 'th' && attr(n, 'data-column')).map(wrap),
      '[id^="view-"]': nodes.filter((n) => attr(n, 'id')?.startsWith('view-')).map(wrap),
      '[data-view]': tagged('data-view'), '[data-sort]': [], '[data-star]': [],
    };
    const byId = new Map(nodes.filter((n) => attr(n, 'id')).map((n) => [attr(n, 'id'), wrap(n)]));
    const document = {
      getElementById: (id) => byId.get(id), querySelector: (selector) => selector.startsWith('#') ? byId.get(selector.slice(1)) : wrap(nodes.find((n) => (attr(n, 'class') ?? '').split(/\s+/).includes(selector.slice(1)))),
      querySelectorAll(selector) {
        if (selections[selector]) return selections[selector];
        const column = selector.match(/^td\[data-column="([^"]+)"\]$/)?.[1];
        if (column) return nodes.filter((n) => n.tagName === 'td' && attr(n, 'data-column') === column).map(wrap);
        throw new Error(`未覆盖的选择器：${selector}`);
      },
    };
    runInNewContext(module, { document, URL, URLSearchParams, location: { search, hash, href: `http://localhost/targets/${search}${hash}` },
      window: { addEventListener() {} }, history: { replaceState() {} }, localStorage: { getItem() { throw new Error('Storage disabled'); } },
    }, { timeout: 5000 });
    return { keys: cards.filter((card) => !card.hidden).map((card) => card.dataset.key), count: Number(byId.get('target-count').textContent),
      segment: selections['[data-filter]'].find((select) => select.dataset.filter === 'segment').value, scrolled,
      view: selections['[id^="view-"]'].find((panel) => !panel.hidden)?.id };
  };
}
