# p6-site-timeline  status=completed

- 已完成八项，仅修改 `site/`，无新增依赖。
- 源码：`lib/{kb,views}.ts`、`components/Evolution{Track,Card}.astro`、`pages/{index,timeline,c/[id]}.astro`、`layouts/Base.astro`、`styles/global.css`。
- 验收与文档：`tests/{t5.test,views.test,t4-pages}.mjs`、`scripts/{check-dist,check-t3}.mjs`、`README.md`。
- 新增测试 16 项；单元测试 55/55、构建验收 14/14 全通过，T3 检查通过。
- Build：126 页，索引 125 页；`dist/timeline/index.html`、全景条、档案面板及移动导航已核验。
- 本次构建：当前 20、接下来 12、预计缓解 4；历程已填 12/57，演化图 82 行。
- 细节：未来窗口取第 1—6 季度；未归组六层的项归背景；旧计数校验适配新增 Chip/页面。无遗留异常；按要求未使用浏览器。

