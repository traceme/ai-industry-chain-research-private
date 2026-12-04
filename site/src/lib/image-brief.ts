export interface ImageBriefPage {
  page: number; slug: string; title: string; kind: string; mobile: boolean;
  width: number; height: number; image: string; ids: string[]; searchText: string;
  sha256: string;
}
export interface ImageBrief {
  version: number; date: string; scanDate: string; sourceCommit: string;
  counts: { boards: number; mobile: number; constraints: number; filed: number; candidates: number; companyOccurrences: number; editorial: number };
  pages: ImageBriefPage[];
}
/** Only the fixed, reviewed edition is published. No arbitrary paths from a manifest. */
export function parseImageBrief(text: string): ImageBrief | null {
  try {
    const data = JSON.parse(text);
    if (![3, 4, 5].includes(data.version) || !/^\d{4}-\d{2}-\d{2}$/.test(data.date) || !/^\d{4}-\d{2}-\d{2}$/.test(data.scanDate) || !/^[a-f0-9]{40}$/.test(data.sourceCommit) || !Array.isArray(data.pages) || !data.counts) return null;
    for (const key of ['boards', 'mobile', 'constraints', 'filed', 'candidates', 'companyOccurrences', 'editorial']) if (!Number.isInteger(data.counts[key]) || data.counts[key] < 0) return null;
    if (data.counts.filed + data.counts.candidates !== data.counts.constraints || data.counts.boards < 1) return null;
    const seen = new Set();
    for (const page of data.pages) {
      if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(page.slug) || seen.has(page.slug)) return null;
      seen.add(page.slug);
      if (typeof page.mobile !== 'boolean' || !['editorial', 'appendix'].includes(page.kind) || page.image !== `${page.mobile ? 'mobile' : 'images'}/${page.slug}.png`) return null;
      if (!Number.isInteger(page.page) || page.page < 1 || !Number.isInteger(page.width) || !Number.isInteger(page.height) || page.width < 1 || page.height < 1) return null;
      if (!/^[a-f0-9]{64}$/.test(page.sha256) || !page.title || typeof page.searchText !== 'string' || !Array.isArray(page.ids) || page.ids.some((id: string) => !/^C\d{2,}$/.test(id))) return null;
    }
    const boards = data.pages.filter((page: ImageBriefPage) => !page.mobile);
    const mobile = data.pages.filter((page: ImageBriefPage) => page.mobile);
    if (boards.length !== data.counts.boards || mobile.length !== data.counts.mobile || mobile.length !== boards.length * 2) return null;
    if (new Set(boards.map((p: ImageBriefPage) => p.page)).size !== boards.length) return null;
    if (boards.filter((p: ImageBriefPage) => p.kind === 'editorial').length !== data.counts.editorial) return null;
    const ids = boards.flatMap((p: ImageBriefPage) => p.ids);
    if (ids.length !== data.counts.constraints || new Set(ids).size !== ids.length) return null;
    for (const board of boards) {
      const pair = mobile.filter((page: ImageBriefPage) => page.page === board.page);
      if (pair.length !== 2 || pair[0].slug !== `${board.slug}-a` || pair[1].slug !== `${board.slug}-b` || JSON.stringify(pair.flatMap((p: ImageBriefPage) => p.ids)) !== JSON.stringify(board.ids)) return null;
    }
    return data;
  } catch { return null; }
}
