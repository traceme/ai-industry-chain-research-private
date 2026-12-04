import { plain, stripEvidence, STAGE_NAMES, type KnowledgeBase, type Entry, type Rent } from './kb.ts';
import { industryDistribution } from './industry-brief.ts';

/** Split only at carrier boundaries: punctuation inside listing parentheses stays intact. */
export function splitCarriers(value = ''): string[] {
  let depth = 0, start = 0;
  const parts: string[] = [];
  for (let i = 0; i < value.length; i++) {
    if ('（('.includes(value[i])) depth++;
    if ('）)'.includes(value[i])) depth = Math.max(0, depth - 1);
    if (!depth && /[、；;]/.test(value[i])) { parts.push(value.slice(start, i)); start = i + 1; }
  }
  parts.push(value.slice(start));
  return parts.map(part => plain(part)).filter(Boolean);
}

const clean = (value?: string) => stripEvidence(value || '').trim() || '未核验';
const validCompany = (row: Rent) => row.company !== '未填' && !/^(相邻环节与名单调整|说明[：:]|备注[：:])/.test(row.company);
function stageHeadline(value: string) {
  const text = value.split(/[；;]/)[0].replace(/[。]$/, '');
  const closers: string[] = [];
  for (const char of text) {
    if (char === '（' || char === '(') closers.push(char === '（' ? '）' : ')');
    else if (char === closers.at(-1)) closers.pop();
  }
  return text + closers.reverse().join('');
}

export function slideCompanies(entry: Entry) {
  const rows = entry.dossier?.rent.filter(validCompany) ?? [];
  if (rows.length) return rows.map(row => ({
    name: row.company, code: row.ticker || '未填', market: row.ticker === '私有' ? '未上市' : row.market || '未填',
    purity: row.purity, note: clean(row.note), registered: false,
  }));
  if (/^(无直接|暂无|未填|—)/.test(entry.holders || '')) return [];
  return splitCarriers(entry.holders).map(part => ({
    name: part.split(/[（(]/)[0].trim(),
    code: part.match(/[（(]([^）)]*)[）)]/)?.[1] || '未填',
    market: '登记载体', purity: '未填', note: `${part}；登记关联，未核验`, registered: true,
  }));
}

/** Presentation uses original stage wording, never a price/stage-derived shortage claim. */
export function presentationDeck(kb: KnowledgeBase) {
  const coverage = industryDistribution(kb);
  const focus = new Set(kb.watchlist.map(row => row.id));
  const cards = kb.entries.map(entry => {
    const dossier = entry.dossier;
    const themes = kb.research.themes.filter(theme => theme.ids.includes(entry.id));
    const stageText = clean(dossier?.fields['阶段'] || entry.hypothesis);
    const rawHeadline = stageHeadline(stageText);
    const stageCodes = [...new Set(stageText.match(/S[0-5]/g) ?? [])];
    const next = dossier?.next;
    const mechanism = clean(kb.why[entry.id]);
    const trigger = next?.trigger ? clean(next.trigger) : themes[0]?.trigger || '待补本项验证条件';
    const reverse = next?.reverse ? clean(next.reverse) : themes[0]?.refutation || '待补本项反证';
    return {
      id: entry.id, name: entry.name, grade: entry.grade, layer: entry.segmentId,
      layerTitle: kb.segments.find(s => s.id === entry.segmentId)?.title || entry.segment || '层级未填',
      themes, focus: focus.has(entry.id), filed: Boolean(dossier),
      mechanism, attribute: entry.attribute || '未填', supply: entry.supply || '未填',
      stage: entry.stage, stageCodes, stageText, stageHeadline: rawHeadline,
      stageLabel: `${entry.stage} ${STAGE_NAMES[entry.stage] || ''}`.trim(),
      annotated: dossier?.annotated || '未标日期', updated: dossier?.updated || '未单独核验',
      scope: dossier ? clean(dossier.fields['供需状态']) : clean((entry.supplySegments || []).map(s => `${s.state}；${s.note}`).join('；')),
      advantage: clean(dossier?.fields['优势状态']),
      trigger, reverse, conditionScope: next?.trigger ? '档案复核条件' : '主线条件，非本项实绩',
      window: next?.windowText || '未建立独立迁移时间判断',
      basis: clean(next?.basis), companies: slideCompanies(entry),
      source: dossier ? `/c/${entry.id}/` : '/ledger/',
      sourceLabel: dossier ? '卡点档案' : '登记原文',
      holderText: clean(entry.holders),
    };
  });
  return { coverage, cards, ids: ['overview', ...cards.map(card => card.id)] };
}
