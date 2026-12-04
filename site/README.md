# AI 产业链研究网站

根目录 Markdown 是唯一研究数据源；本目录为只读 Astro 静态展示层。规则见 `../docs/RESEARCH-CHARTER.md`，当前网站规格见 `../docs/SITE-DESIGN.md` §4.6。Node.js 22.12+。

## 构建与预览

```sh
cd site
npm install
npm test
npm run build
node scripts/check-dist.mjs
npm run preview -- --host 127.0.0.1
```

开发：`npm run dev`，端口 4322。`npm run build` 顺序执行 Astro、Pagefind、构建硬门和所有构建页面测试。`dist/` 与依赖均为生成物，不提交。预览与常驻服务都运行 `scripts/serve.mjs`，只接受 GET/HEAD，提供静态文件与真实 HTTP 301；开发服务器仍为 Astro。

## 页面与导航

| 路由 | 内容与来源 |
| --- | --- |
| `/` | 标题「瓶颈图谱」；本周变化、KPI、需求加六级约束、17 个环节、卡点说明、下一站、背景、术语、底部风险块 |
| `/targets/` | 公司卡片／表格／市场矩阵；默认美股含 ADR，登记未核验默认隐藏；公司、档案公司表、登记表逐层聚合 |
| `/rotation/` | 缓解中、共识顶、确认中、接下来、候选五卡；候选评估、六级矩阵与缓解时间轴 |
| `/ledger/` | 全部登记卡点及供需、优势、准入等组合筛选 |
| `/panel/` | 28 天变化流（默认 10 条）、十类观察、最近扫描、账本入口 |
| `/timeline/` | 当前／接下来／预计供给响应、2022Q1—2032Q4 阶段图 |
| `/progress/` | 研究深度、任务、质量、预测与实际、被否定假说、公司与复盘入口 |
| `/brief/` | 结论表、研究叙述、KPI、估值对照、质量和里程碑；页尾风险块、A4 打印 |
| `/search/` | 本地 Pagefind 搜索；构建产物须经 HTTP 提供 |
| `/c/[ID]/` | 卡点全文；未建档登记项保留缺字段页面 |
| `/companies/[slug]/` | `companies/*.md` 公司全文；主载体、关联卡点与准入 |
| `/map/[slug]/` | `map/*.md` 结构层全文与关联卡点 |
| `/reviews/`、`/reviews/[slug]/` | 候选评估与复盘索引／全文 |
| `/signals/[slug]/` | 信号与下划线账本全文；长账本分节折叠并支持锚点展开 |

桌面导航：图谱、标的、轮动、台账、面板、演化、进展、汇报、搜索。
移动底栏：图谱、标的、轮动、面板、搜索。

首页代码链接 `/targets/#TICKER`，每个载体都有唯一锚点；进入该锚点时切回卡片、解除可能遮住该公司的筛选并定位。层头链接 `/targets/?segment=XX`，环节与默认美股、非登记条件按 AND 生效，允许空结果。`?view=market` 打开市场矩阵。三页都有折叠术语行；风险块位于首页底部、标的页顶部与汇报页尾（面板也保留）。

### 旧路由

| 旧地址 | 301 目标 |
| --- | --- |
| `/purity/` | `/targets/?view=market` |
| `/migration/` | `/rotation/` |

`astro.config.mjs` 维护唯一 redirects 配置；`build.redirects: false` 禁止生成旧 HTML。静态服务读取同一配置返回 301，保留额外查询参数，不覆盖目标指定的 `view=market`。部署到其他静态托管时也须配置这两个服务器重定向，不能只依赖静态文件。

## 数据与展示边界

`kb.ts` 负责纯解析，`load.ts` 只读文件，`views.ts` 负责视图聚合，`target-filters.ts` 负责三种标的视图共用的 AND 筛选。页面间统计以视图为准：`currentCount` 来自 `currentBinding`；首页 KPI、轮动共识顶加确认中、汇报结论表使用同一集合。长期停留项仍包含在当前总数内。

`highlightRow` 逐个判断供需段，括注「（候选）」或「(候选)」的段不参与高亮。存在已确认普遍紧张段，或 S2/S3、局部紧张、A 级且重要程度高时才高亮。缺多段字段时回退到单值，缺单值不高亮；不改变档案阶段与计数。

`src/middleware.ts` 与 `lib/presentation.mjs` 在构建渲染时统一展示措辞。保留数值、限定条件、链接、锚点及机器筛选数据；全文正文保留原文。全文豁免仅允许 `/reviews/[slug]/`、`/signals/[slug]/`、`/c/[ID]/`、`/map/[slug]/`、`/companies/[slug]/` 内标记 `data-research-body` 的原始正文，理由是历史研究与引用需要逐字可审计。页头、目录、侧栏、列表、风险提示和术语均不豁免。C 档案的合成公司概览不属于原始正文。

## 测试分层

| 层次 | 命令／文件 | 作用 |
| --- | --- | --- |
| 不变量与回归 | `npm test`；`tests/*.test.mjs` | 解析、缺字段、市场与准入、集合关系、候选段高亮、正文豁免边界、HTTP 301。普通研究更新不应改变规则断言 |
| 数据快照 | `tests/t8-snapshot.test.mjs`（随 npm test） | 七格精确计数、代表代码、高亮集合、五卡成员和顺序；注明对应构建日 |
| 构建硬门 | `node scripts/check-dist.mjs` | 独立读取源码与全部构建 HTML，失败以非零码退出 |
| 页面集成 | `tests/t4-pages.mjs`、`t9`—`t12`、`p5-pages.mjs`（随 build） | 导航、页内结构、打印 CSS、正文保留、风险位置、实际打包筛选脚本与隐藏锚点 |
| 补充 DOM 检查 | `node --experimental-strip-types scripts/check-t3.mjs` | 当前标的市场矩阵、进展任务折叠、日志、首页档案直链与横滚 CSS |
| 浏览器人工验收 | 内网 HTTP 预览 | 1280／390 宽、浅深主题、筛选与定位、Pagefind 搜索、真实几何和截图 |

构建检查与 DOM 模拟不代替浏览器视觉验收。`target-ui-check.mjs` 执行构建后的标的脚本和真实生成数据，覆盖 URL 环节参数、默认条件、空结果及锚点切换；不启动浏览器、不读取网络。

### check-dist 硬门

1. 从登记表、C 档案、map/reviews/signals/companies 文件独立发现期望页面；含 targets、rotation、reviews 索引和所有公司路由，拒绝遗留 purity/migration HTML；Pagefind UI 与索引资源必须齐全。
2. 扫描全部 HTML 的展示文字、跨标签连续文字、title／aria-label／alt／placeholder／meta 内容。禁止词：买入、卖出、加仓、减仓、目标价、入场、确信度、胜率、赔率、概率、涨幅、收益率、数倍股、持仓、仓位、已完成、进行中、正在兴起、机构入场、消化涨幅、最佳时机。命中必须为 0。仅豁免上文五类原始正文；脚本、样式、URL 和 data 属性是程序数据，不作为展示文字。免责声明没有额外白名单。
3. 内部术语「拿租者」「观察窗」「回溯推断」同范围扫描，命中必须为 0。
4. 从实际 HTML 读取首页当前 KPI、两张轮动卡计数及汇报结论表行数，三者相等；轮动卡成员行数还须等于标注计数。
5. 确定性抽取首页 5 条「一句话」和轮动 5 条「下一站」引文，在 `map/*.md` 或 `constraints/*.md` 原始文件逐字匹配，共 10 条。引文的内部术语改写部分单独展示，限定条件完整保留；不按匹配结果挑样本，不豁免缺来源。
6. 全站桌面 9 项／移动 5 项导航及顺序一致；三页术语、三处风险块齐全。首页代码锚点存在，所有环节链接有对应选项且实际打包脚本正确过滤，公司表链接的公司路由存在。

### 复盘后快照更新

1. 先由研究流程更新根 Markdown、依据、反证与变更日志；网站任务不自行改研究结论。
2. 运行 `npm test`。若不变量失败，修解析或聚合；不要为消除失败修改规则。
3. 若只有 T8 精确快照失败，核对对应 Markdown 和 `mapLevels`／`highlightRow`／`rotationCards` 输出。记录研究变动原因后整体更新快照及构建日期；候选标记、成员增减与代表代码变化必须能解释，不能只复制失败值。
4. 运行 `npm test && npm run build && node scripts/check-dist.mjs`，检查三处当前、逐字来源、跨页链接。需要时运行补充 DOM 检查。
5. 重启常驻服务并检查 HTTP、旧路由 301、Pagefind 搜索与双主题移动截图。依授权另行提交源文件，排除依赖和生成输出。

## 内网常驻服务

服务：`com.ai-chain.serve`，地址 `http://172.16.22.239:4322/`；现有 LaunchAgent 调用本目录 `npm run serve`。

```sh
launchctl kickstart -k gui/$(id -u)/com.ai-chain.serve
curl -s -o /dev/null -w '%{http_code}' http://172.16.22.239:4322/
curl -s -o /dev/null -w '%{http_code}' http://172.16.22.239:4322/targets/
curl -s -o /dev/null -w '%{http_code}' http://172.16.22.239:4322/rotation/
curl -I http://172.16.22.239:4322/purity/
curl -I http://172.16.22.239:4322/migration/
```

三页应为 200，旧地址应为 301。日志为 `/tmp/ai-chain-serve.log` 与 `/tmp/ai-chain-serve.err`。若当前执行环境拒绝服务控制或浏览器访问，记录实际结果，不将 DOM 检查或旧截图当作新验收。

2026-10-10 P5：114 项单测、42 项构建页面测试和全部硬门通过，159 页；三处当前均为 22；逐字来源 10/10；代码锚点 246 条、环节链接 18 条、档案公司链接 70 条。快照已核对，C31 候选衬底段移出高亮；研究数据仍有 5 处载体格与章程冲突、C10/C22 待定历程解析提示，本站按真实数据展示，不在网站层改写。

本次服务验收：`launchctl kickstart` 两次均返回 `Operation not permitted`；现有服务的 `/`、`/targets/`、`/rotation/` 两轮均为 200，`/purity/`、`/migration/` 仍为 404。301 实现和测试已准备好，需要成功重启后生效。浏览器自动审批拒绝内网页面访问，理由是此前拒绝了该地址权限；禁止绕行访问。故未生成 `screenshots/t8-{home,targets,rotation}-390-final.png`，双主题与 HTTP 搜索交互也未验收，旧截图不代表本轮结果。

### 同日分批扫描

本周面板按最新扫描日期汇总所有同日批次，完全相同的类别文字只显示一次；不同陈述和未知项保留，缺失类别不回填旧周。阶段候选及立即复核同样汇总，原文入口逐份列出。`latestScan`保留日期锚兼容，`latestScans`为当前全部批次；历史变化流仍只读取最近四份扫描。
