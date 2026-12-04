# p6-site-timeline-fix  status=completed

改动：[timeline.astro](site/src/pages/timeline.astro)、[EvolutionCard.astro](site/src/components/EvolutionCard.astro)、[global.css](site/src/styles/global.css)。
验证：55 项测试＋14 项产物验收通过；build 127 页；摘要隐藏及锚点检查通过。
实现：两行卡片约 58px、图行约 53px；色条高度不变；≥960px 栏高限 72vh、标题粘性置顶；长文省略并保留提示。
断言：未修改；桌面、窄屏、双主题及搜索已检查。
异常：仅 C10/C22 既有非法历程行警告，知识库未改。

