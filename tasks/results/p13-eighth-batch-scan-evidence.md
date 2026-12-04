# P13 第八批：芯片部署与先进封装扫描

2026-10-15。六行逐项人工核验；取数结果不等于指标齐备。实际使用、生产声明、计划、产品规格与研究机构模型分别记录，不改变阶段、级别及重点跟踪方向。

## 客户部署与同项目去重

| 项目 | 已有证据 | 尚未落实/取得 | 来源 |
|---|---|---|---|
| HUMAIN MI355X | 厂商与客户联合声明已上线生产服务 | 已上线GPU数、MW、利用率、独立验收 | [amd-humain](https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live)（2026-08-31） |
| HUMAIN MI400 | 最多250MW，2027启动、目标下半年上线 | 属于至2030最多1GW计划，不与总目标相加 | [amd-humain](https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live)（2026-08-31） |
| Anthropic MI450/Helios | 最多2GW、首1GW从2027H1开始；另称已使用MI355X | 既有MI355X规模未知；未来部署和最多50亿美元股权投资均非已兑现 | [amd-anthropic](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)（2026-07-22） |
| Helion机架 | 10月12日发布蓝图，CPU与CPU/GPU配置，开发中 | 计划11月可用；与Helios名称、产品定位不同；伙伴引述不是客户验收 | [amd-helion](https://ir.amd.com/news-events/press-releases/detail/1301/introducing-amd-helion-agentic-ai-compute-at-rack-scale)（2026-10-12） |

【判断】C01-3有生产状态里程碑与新计划，改部分读数；尚无同项目上线容量的可比增量，不能据公告认定技术收费能力已被削弱。AMD—Anthropic股权投资须在资金质量复核中核实交割、资金流向与采购，不能仅凭相互承诺认定资金循环已发生。

## 逐项证据与缺口

### C01-3

【事实／公司宣称生产上线·一手】HUMAIN MI355X已服务客户，上线GPU数/MW仍未披露；下一阶段最多250MW从2027启动、目标下半年开始上线，属于至2030最多1GW目标，不能相加。来源：[amd-humain](https://ir.amd.com/news-events/press-releases/detail/1298/amd-cisco-and-humain-expand-saudi-arabias-ai-infrastructure-as-amd-instinct-systems-go-live)（2026-08-31）。【计划·一手】Anthropic最多2GW MI450/Helios、首1GW从2027H1开始；另有既有MI355X使用表述，不可写成Anthropic从未使用AMD，规模仍未知；AMD最多50亿美元未来股权投资不算实付。来源：[amd-anthropic](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus)（2026-07-22）。10月12日Helion为另一机架蓝图，开发中、计划11月可用，不能当已验收；来源：[amd-helion](https://ir.amd.com/news-events/press-releases/detail/1301/introducing-amd-helion-agentic-ai-compute-at-rack-scale)（2026-10-12）。联合公告同源，暂无本周具名客户生产容量增量。

读数期：2026-07-22/08-31/10-12；核验10-15；计划与实际分列；状态：部分读数。

### C01-4

【模型／二手】Epoch年末CoWoS容量锚点2025年6.5–7.5万、2026年9–11万片/月，援引行业报道再线性插值，非厂商实绩、季度均值或S/L分项；网页未给可核修订日，不能把访问日写来源更新日。来源：[epoch-method](https://epoch.ai/data/ai-chip-components-documentation/methodology)（2026-10-15访问，非披露日期）。【共识／预测】TrendForce 4月稿预计2027略缓、扩产超过60%，未给统一等效有效产能或SKU交期序列；来源：[trendforce-packaging](https://www.trendforce.com/presscenter/news/20260430-13028.html)（2026-04-30）。本轮目录虽有新行业报道，未取得该模型本周修订、同类有效产出和HBM实际供货起点。

读数期：模型更新时间未注明；TrendForce2026-04-30；访问2026-10-15；状态：部分读数。

### C12-1

【事实／管理层表述及指引·一手】Q2法说称先进封装仍限制客户增长、欢迎替代供给；全年资本预算600–640亿美元，10%–20%含先进封装/测试/光罩等，不能当CoWoS专项。来源：[tsmc-q2-transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-08/3e494f0c14dd0890f897aa044415e21d93486cc4/TSMC%202Q26%20Transcript.pdf)（2026-07-16）。Q3财务和演示已发布，本次管理报告给集团Q3资本支出138.4亿美元，并未给CoWoS/SoIC有效月产能或外包量；来源：[tsmc-q3-management](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf)（财期2026-09-30；发布2026-10-15）。最新目录有音频但本次未取得Q3官方文字问答；来源：[tsmc-q3-index](https://investor.tsmc.com/english/quarterly-results/2026/q3)（2026-10-15访问，非披露日期）。原季度待发布改部分，不能把已发集团财报与仍缺产品口径混同，也不推定Q3短缺表述无变化。

读数期：Q2法说2026-07-16；Q3财期09-30/发布10-15；核验10-15；状态：部分读数。

### C12-2

【事实／取数边界】已读台积电Q2官方法说及Q3公开财务/演示、TrendForce4月封装稿；未取得同CoWoS子类型、尺寸、客户的下单至交付周数、预订终点或净报价序列。来源：[tsmc-q2-transcript](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-08/3e494f0c14dd0890f897aa044415e21d93486cc4/TSMC%202Q26%20Transcript.pdf)（2026-07-16）；[tsmc-q3-presentation-current-link](https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/9f58506f6f114f91cefbf86820cc63297b39b130/3Q26%20Presentation%20%28E%29.pdf)（财期2026-09-30；发布2026-10-15）；[trendforce-packaging](https://www.trendforce.com/presscenter/news/20260430-13028.html)（2026-04-30）。Epoch的CoWoS约8周是将组件耗用分配到销售前季度的模型假设，不是本指标客户订单交期；来源：[epoch-method](https://epoch.ai/data/ai-chip-components-documentation/methodology)（2026-10-15访问，非披露日期）。维持本周未取，不据此认定没有变化。

读数期：未取；2026-10-15复核；历史稿2026-04-30/07-16；状态：本周未取。

### C12-5

【事实／产品规格·一手】Rubin为两颗计算die单封装、HBM4最多288GB/12-Hi、峰值22TB/s；规格不等于实际配置均值和交货数量。来源：[nvidia-rubin](https://developer.nvidia.com/blog/inside-nvidia-rubin-gpu-architecture-powering-the-era-of-agentic-ai/)（2026-07-21）。台积电2025年报区分CoWoS-S/R/L和SoIC：L在2025为量产第二年，更大interposer产品目标2026量产；这是历史披露/计划，不是本周新验收。来源：[tsmc-annual25](https://investor.tsmc.com/sites/ir/annual-report/2025/2025%20TSMC%20Annual%20Report.E.pdf)（2025年报；2026-10-15补核）。未取得固定SKU对应封装子类型/面积、客户实际交付及良率，不能将容量上限乘计划GPU量估算已用封装供给。

读数期：规格2026-07-21；年报2025年度；补核2026-10-15；状态：部分读数。

### C12-6

【事实／技术公告及计划·一手】ASE 310×310mm面板线公告目标2027H1投产，兼容FOCoS/FOCoS-Bridge、线距分别2/2及8/8μm；96,100mm²为几何总面积，不能当扣边缘/缺陷/良率后的有效产出。来源：[ase-panel](https://www.aseglobal.com/press-room/310x310)（2026-05-26）。Intel页面称EMIB家族自2017量产并列EMIB-T特征，不能推成EMIB-T自2017量产；Foveros-R为2027准备就绪计划。来源：[intel-packaging](https://www.intel.com/content/www/us/en/foundry/packaging.html?campid=foundry_ao_2025&cid=iosm&content=100009296680072&icid=ifs-intel-foundry-services-campaign)（2026-10-15访问，非披露日期）。未取到上述新增路线具名客户合格量产、独立收入和同规格成本优势；维持部分，不认定CoWoS约束解除。

读数期：ASE2026-05-26；Intel页面未注更新日；访问2026-10-15；状态：部分读数。

## 来源边界与后续

- 本轮新读七个页面/版本，返回正文已按以上字段检查；保存来源URL、SHA及原文路径。旧目录演示文件与当前目录文件分别留存，不把URL变动自动视为实质经营变化。
- TSMC Q3目录目前有音频入口，未取得官方文字问答；本轮没有把第三方全文转载当一手，也没有将Q2表述移成Q3。下一步补公开官方问答或可核对的原始音频段。
- 来源同公司发布/客户联合引述不重复计独立；Epoch模型依赖行业转述，TrendForce公开研究属于预测/共识，不等同厂家验收。
- 本批没有补造固定SKU交期、价格或已交付数量。六行复核支持扫描结果和缺口记录，不证明核心字段完整；完整周扫描和四项总目标继续。
