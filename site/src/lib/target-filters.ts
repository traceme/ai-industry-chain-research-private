/** Shared by the three views; search is limited to identities. */
export interface TargetFilterRow {
  themes?: string[];
  markets: string[]; levels: string[]; segments: string[]; purity: string; admission: string;
  stage: string; supply: string; company: boolean; registerOnly: boolean; search: string;
}
export interface TargetFilters {
  theme?: string;
  market: string; level: string; segment: string; purity: string; admission: string;
  stage: string; supply: string; company: boolean; registered: boolean; search: string;
}
export const DEFAULT_TARGET_FILTERS: TargetFilters = {
  market: '美国', level: '', segment: '', purity: '', admission: '', stage: '', supply: '',
  company: false, registered: false, search: '', theme: '',
};
export function targetMatches(row: TargetFilterRow, filters: TargetFilters): boolean {
  return (!filters.theme || Boolean(row.themes?.includes(filters.theme))) &&
    (!filters.market || row.markets.includes(filters.market)) &&
    (!filters.level || row.levels.includes(filters.level)) &&
    (!filters.segment || row.segments.includes(filters.segment)) &&
    (!filters.purity || row.purity === filters.purity) &&
    (!filters.admission || row.admission === filters.admission) &&
    (!filters.stage || row.stage === filters.stage) && (!filters.supply || row.supply === filters.supply) &&
    (!filters.company || row.company) && (filters.registered || !row.registerOnly) &&
    (!filters.search.trim() || row.search.toLocaleLowerCase().includes(filters.search.trim().toLocaleLowerCase()));
}
