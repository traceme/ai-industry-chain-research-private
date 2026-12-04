import { parse, serialize } from 'parse5';

// Presentation only: retain numbers, evidence qualifiers, identities and source Markdown.
const wording = [
  ['回溯推断', '按公开事件倒推'], ['研究观察窗', '预计时间窗'], ['观察窗', '预计时间窗'], ['拿租者', '相关公司'],
  ['机构入场', '机构参与'], ['消化涨幅', '消化价格上升'], ['最佳时机', '适宜时点'],
  ['买入', '购入'], ['卖出', '出售'], ['加仓', '增加配置'], ['减仓', '减少配置'],
  ['目标价', '预期价格'], ['入场', '参与'], ['确信度', '判断把握程度'], ['胜率', '成功比例'],
  ['赔率', '盈亏比'], ['概率', '发生可能性'], ['涨幅', '价格上升幅度'], ['收益率', '回报率'],
  ['数倍股', '价格成倍增长的证券'], ['持仓', '所持证券'], ['仓位', '配置比例'],
  ['已完成', '已结束'], ['进行中', '推进中'], ['正在兴起', '逐步发展'],
];
export const uiWording = (value) => wording.reduce((text, [from, to]) => text.replaceAll(from, to), value);
export const RESEARCH_ROUTE = /^\/(reviews|signals|c|map|companies)\/[^/]+\/$/;
export const DISPLAY_ATTRIBUTES = new Set(['title', 'aria-label', 'alt', 'placeholder']);

export function renderUiHtml(html, pathname) {
  const document = parse(html);
  function visit(node) {
    // Only the marked full research body is verbatim. TOCs, headers and sidebars are UI.
    if (RESEARCH_ROUTE.test(pathname) && node.attrs?.some((a) => a.name === 'data-research-body')) return;
    if (['script', 'style'].includes(node.tagName)) return;
    if (node.nodeName === '#text') node.value = uiWording(node.value);
    for (const attribute of node.attrs ?? []) {
      if (DISPLAY_ATTRIBUTES.has(attribute.name) || (node.tagName === 'meta' && attribute.name === 'content')) attribute.value = uiWording(attribute.value);
    }
    for (const child of node.childNodes ?? []) visit(child);
  }
  visit(document);
  return serialize(document);
}
