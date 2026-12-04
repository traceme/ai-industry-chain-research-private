/** Research prose and membership are owned by Markdown, never inferred from ticker names. */
export interface ResearchTheme { id: string; title: string; scope: string; question: string; ids: string[]; trigger: string; refutation: string }
export interface ResearchStep { id: string; title: string; ids: string[]; tickers: string[]; thesis: string; check: string }
function table(text: string, heading: string): string[][] {
  const section = text.split(`## ${heading}\n`)[1]?.split(/\n## /)[0] ?? '';
  return section.split('\n').filter((line) => /^\|/.test(line)).slice(2)
    .map((line) => line.split('|').slice(1, -1).map((cell) => cell.trim()));
}
const ids = (value = '') => [...new Set(value.match(/\bC\d{2,}\b/g) ?? [])];
export function parseResearch(text = '') {
  text = text.replace(/\r\n/g, '\n');
  const themes: ResearchTheme[] = table(text, '研究主线').filter((r) => r.length === 7 && /^[a-z-]+$/.test(r[0])).map(([id, title, scope, question, links, trigger, refutation]) => ({ id, title, scope, question, ids: ids(links), trigger, refutation }));
  const optics: ResearchStep[] = table(text, '光互联路径').filter((r) => r.length === 6).map(([id, title, links, carriers, thesis, check]) => ({ id, title, ids: ids(links), tickers: carriers.split(',').map((v) => v.trim()).filter((v) => /^[A-Z][A-Z0-9.-]*$/.test(v)), thesis, check }));
  const horizons = table(text, '轮动的三个问题').filter((r) => r.length === 3).map(([id, title, description]) => ({ id, title, description }));
  return { themes, optics, horizons };
}
export function themesFor(ids: string[], themes: ResearchTheme[]): string[] {
  return themes.filter((theme) => theme.ids.some((id) => ids.includes(id))).map((theme) => theme.id);
}
