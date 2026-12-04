# T2 候选评估回写核对

日期：2026-10-10。结论：四份档案已补观察段，候选账本对应两行已改为“并入现有”；阶段、供需及拿租者未变。

## 范围与口径

交接正文虽写“三份档案”，逐项指定的是 C34、C20、C33、C19，按四份执行。“并入现有”表示观察内容已落档，不表示确认短缺或持续收费权；保留原候选评估作为历史记录。未修改扫描清单、登记表、公司档案或 watchlist，未执行 git。

| 文件 | 回写内容 |
|---|---|
| constraints/C34-optical-dsp.md | TIA／Driver 二阶输入；集成驱动、线性接收、独立前端价值迁移分别观察，沿用 MACOM 既有外围行 |
| constraints/C20-advanced-packaging-equipment.md | 光子贴装与主动对准；规格、合同、光学性能、合格吞吐和验收回款分开 |
| constraints/C33-cpo.md | 光引擎规模制造二阶输入一句，关联 C20 组装对准与 C19 测试老化 |
| constraints/C19-semiconductor-test.md | FormFactor 光学功能测试、Aehr 晶圆级老化生产复购及出货计划分开，交叉引用 R8 收入核验 |
| reviews/_candidates.md | TIA／Driver、CPO／FAU 耦合贴装两行改“并入现有”，原复核触发保留 |

上述业务文件均追加本日变更日志。快照机械比对确认：四档除新增段及日志外逐字不变，候选账本除两处状态及日志外逐字不变。

## 来源复核与边界

沿用两份候选评估，并复访原始来源；Aehr 通过 agent-reach 的 Jina Reader 读取，其余通过原站网页/PDF 读取。下载文本存独立临时目录，使用 `python3 -I` 读取。以下均为企业一手披露，非独立客户验收；同一公司多份资料不重复计独立主体。

- Marvell Ara 发布：2024-12-03，实绩（产品发布）；集成驱动与外部 TIA 分开。https://www.marvell.com/company/newsroom/marvell-unveils-industrys-first-3nm-1-6tbps-pam4-interconnect-platform.html
- Ara T 产品说明：访问 2026-10-10，未标具体发布日期，实绩（产品规格）；发射重定时与接收线性 TIA 分开。https://www.marvell.com/content/dam/marvell/en/public-collateral/dsp/marvell-ara-t-1-6t-transmit-retimed-pam4-product-brief.pdf
- MACOM PURE DRIVE：访问 2026-10-10，未标发布日期，实绩（可供声明）；不等于客户验收或合格产量。https://www.macom.com/pure-drive-linear-architecture
- Mycronic：2026-08-28，实绩（产品规格）；贴装和主动对准不同。https://www.mycronic.com/product-areas/die-bonding/news--events/news/experience-mrsis-advanced-photonics-assembly-solutions-at-cioe-2026/
- 罗博特科：2026-05-06，合同；匿名公司 B 的量产测试、耦合及服务采购，不猜客户身份，不等同收入。https://static.cninfo.com.cn/finalpage/2026-05-06/1225280575.PDF
- FormFactor：2026-03-20，实绩（产品规格）；光学功能测试不等于可靠性老化或本期 CPO 收入。https://www.formfactor.com/blog/2026/triton-scaling-silicon-photonics-wafer-test-for-high-volume-manufacturing/
- Aehr：2026-08-04，合同（生产复购）与计划分别标注；出货预计为 2027 年上半年，不当作已交付。https://www.aehr.com/2026/08/aehr-test-systems-expands-silicon-photonics-production-momentum-with-follow-on-production-order-from-lead-customer/

交接将重复生产订单指向 R8 第 11 条，但该条实际核验收入和业务范围。本次分别引用 R8 历史核验与 Aehr 原始订单公告，未把财务收入当成订单证据。所有原站复访日为 2026-10-10。

## 验证

- `npm test`：118/118 通过。
- `npm run build`：159 页构建通过，内置 42 项页面测试全过。
- `node --experimental-strip-types scripts/check-dist.mjs`：159/159 页面；禁词与内部术语均为 0；三处当前计数 22/22/22；逐字来源抽查 10/10；导航、术语与风险检查通过。
- `carrierConflicts(loadKnowledgeBase()).length`：0；解析出的两项候选状态均为“并入现有”。
- 表格原始列数核对：constraints 全目录、companies、watchlist，另含本次 map 与候选账本，合计 87 份文件、563 个表格，表头/分隔行/数据行不一致为 0。
- 本地 HTTP 预览：agent-browser 在 `/search/` 输入 `TIA`，结果包含 C34 新增“二阶输入：TIA／Driver 模拟前端”；C34 HTTP 响应为 200。新增 C19/C20/C33 跨档链接的编码 URL 与实际标题锚点核对一致。
- 验证日志：本机 `/tmp/ai-chain-p10-followup/T2-test.log`、`T2-build.log`、`T2-check-dist.log`；临时资料不入仓库。

## 未解决项

同规格交期、净价、客户验收及主题资本回报仍未核实，已写入观察段和复核条件。浏览器搜索结果点击后的自动导航等待未完成，以搜索结果检出、HTTP 响应和构建锚点核对分别记录，不宣称点击链路通过。内网常驻服务未重启；需要 审核人员 或委托人按交接流程重启服务。
