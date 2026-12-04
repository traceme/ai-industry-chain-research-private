import type { Document } from './kb.ts';

/** Curated Markdown is the content source; an invalid brief must not silently disappear. */
export function bottleneckBrief(document: Document) {
  if (!document.date || !document.sections.length) throw new Error('2027演示摘要缺少日期或章节');
  const ids = new Set<string>();
  return document.sections.map(section => {
    const divider = section.title.indexOf('｜');
    const id = section.title.slice(0, divider).trim();
    const title = section.title.slice(divider + 1).trim();
    if (divider < 1 || !/^[a-z][a-z0-9-]*$/.test(id) || !title || ids.has(id)) {
      throw new Error(`演示章节标识缺失、无效或重复：${section.title}`);
    }
    ids.add(id);
    return {
      id, title, date: document.date,
      // Outer slide supplies a unique heading; retain Markdown body, links and evidence labels.
      html: section.html.replace(/^\s*<h2\b[^>]*>[\s\S]*?<\/h2>\s*/, ''),
    };
  });
}
