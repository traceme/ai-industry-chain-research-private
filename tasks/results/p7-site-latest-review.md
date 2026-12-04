# p7-site-latest-review  status=completed

修改 site/ 下的 [kb.ts](site/src/lib/kb.ts)、[kb.test.mjs](site/tests/kb.test.mjs)、[t4-pages.mjs](site/tests/t4-pages.mjs)：日期优先、同日链尾优先、slug 降序兜底；各取首个非空解析结果，支持段落式否定条目。
`npm test` 68/68 通过；`npm run build` 成功，页面验收 19/19 通过。
真实数据下 `/brief/` 否定节为 8 条，来源 `2026-10-10-goal-review`。

