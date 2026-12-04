/** Relationships are research overlays. They never change dossier stages or audit status. */
export interface SupplyRelation {
  id: string;
  kind: string;
  title: string;
  ids: string[];
  mechanism: string;
  support: string;
  refutation: string;
  baseline: string;
  next: string;
}

export function parseSupplyRelations(text = '', knownIds?: string[]): SupplyRelation[] {
  const section = text.replace(/\r\n/g, '\n').split('## 关系清单\n')[1]?.split(/\n## /)[0] ?? '';
  const rows = section.split('\n').filter(line => line.startsWith('|')).slice(2)
    .map(line => line.split('|').slice(1, -1).map(cell => cell.trim()));
  const counts = new Map<string, number>();
  for (const row of rows) counts.set(row[0], (counts.get(row[0]) ?? 0) + 1);
  return rows.flatMap(row => {
    if (row.length !== 9) return [];
    const [id, kind, title, links, mechanism, support, refutation, baseline, next] = row;
    if (!/^SD\d{2}$/.test(id) || counts.get(id) !== 1 || !kind || !title || !mechanism || !support || !refutation) return [];
    const ids = [...new Set(links.match(/\bC\d{2,}\b/g) ?? [])].filter(cid => !knownIds || knownIds.includes(cid));
    if (!ids.length) return [];
    return [{ id, kind, title, ids, mechanism, support, refutation, baseline: baseline || '基线与原始窗口未知', next: next || '下一原件未限定' }];
  });
}
