import { CHAIN_GROUPS, type KnowledgeBase } from './kb.ts';

/** Coverage inventory only. Never derives a confirmed shortage from stage labels. */
export function industryDistribution(kb: KnowledgeBase) {
  const label = (...values: (string | undefined)[]) => values.find((value) => value && value !== '未填') || '未填';
  const entries = kb.entries.map((entry) => ({
    id: entry.id,
    name: entry.name,
    layer: entry.segmentId,
    mechanism: label(entry.dossier?.attribute, entry.attribute),
    supplyLabel: label(entry.dossier?.supply, entry.supply),
    hasDossier: Boolean(entry.dossier),
    evidenceScope: entry.dossier ? '有档案；证据以原文日期与范围为准' : '登记假设，未核验',
    href: entry.dossier ? `/c/${entry.id}/` : '/ledger/',
  }));
  const layers = kb.segments.map((segment) => {
    const members = entries.filter((entry) => entry.layer === segment.id);
    return {
      id: segment.id,
      title: segment.map?.title || segment.title,
      href: segment.map ? `/map/${segment.map.slug}/` : null,
      entries: members,
      filed: members.filter((entry) => entry.hasDossier).length,
    };
  });
  const themes = kb.research.themes.map((theme) => ({
    ...theme,
    entries: entries.filter((entry) => theme.ids.includes(entry.id)),
  }));
  const groups = Object.entries(CHAIN_GROUPS).map(([title, ids]) => ({
    title, layers: layers.filter((layer) => ids.includes(layer.id)),
  }));
  return {
    entries, layers, themes, groups,
    filed: entries.filter((entry) => entry.hasDossier).length,
    withoutLayer: entries.filter((entry) => !layers.some((layer) => layer.id === entry.layer)).map((entry) => entry.id),
    withoutTheme: entries.filter((entry) => !themes.some((theme) => theme.entries.some((member) => member.id === entry.id))).map((entry) => entry.id),
  };
}
